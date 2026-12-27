"""Composition root. Importing the module never opens a DB or SMTP connection."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException
from starlette.middleware.cors import CORSMiddleware

from app.api.errors import RequestMetadataMiddleware, error_response
from app.api.middleware import BoundedJSONMiddleware
from app.api.router import router
from app.config.api_config import build_mailer
from app.use_cases.enquiries.deliver import DeliverNext
from app.use_cases.enquiries.submit import SubmitEnquiry
from app.version import service_version
from common.config.settings.models import Settings
from common.lifecycle import application_lifespan
from infrastructure.persistence.enquiries import SqliteStore


def create_app(
    *,
    store=None,
    origins=(),
    worker=None,
    development=False,
    stand_docs=False,
    additional_routers=(),
):
    if store is None:
        settings = Settings.from_env()
        store = SqliteStore(settings.enquiries.database_path)
        worker = DeliverNext(store, build_mailer(settings.enquiries.smtp))
        origins, development = settings.origins, settings.development
        stand_docs = settings.stand_docs
    app = FastAPI(
        title="SUDEO API",
        version=service_version(),
        description="Modular backend. Enquiries is the first bounded context.",
        docs_url="/api/docs/" if stand_docs else "/docs" if development else None,
        swagger_ui_oauth2_redirect_url=None if stand_docs else "/docs/oauth2-redirect",
        redoc_url=None,
        openapi_url="/api/openapi.json" if stand_docs else "/openapi.json" if development else None,
        lifespan=application_lifespan(worker),
    )
    app.add_middleware(
        BoundedJSONMiddleware,
        origins=origins,
        paths=frozenset({"/api/enquiries", "/api/v1/enquiries"}),
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=list(origins),
        allow_methods=["POST"],
        allow_headers=["Content-Type", "Idempotency-Key"],
        allow_credentials=False,
    )
    app.add_middleware(RequestMetadataMiddleware)
    app.state.store = store
    app.state.enquiries = SubmitEnquiry(store)
    app.state.readiness_checks = (store.counts,)

    @app.exception_handler(RequestValidationError)
    async def invalid_request(request: Request, exc: RequestValidationError):
        errors = exc.errors()
        if any(tuple(error["loc"][:2]) == ("header", "Idempotency-Key") for error in errors):
            return error_response("invalid_idempotency_key", 400, request=request)
        if any(error["type"] == "json_invalid" for error in errors):
            return error_response("invalid_json", 400, request=request)
        allowed = {"name", "contact", "service", "task", "page", "submittedAt", "utm"}
        fields = sorted(
            {
                str(error["loc"][1])
                if len(error["loc"]) > 1 and error["loc"][1] in allowed
                else "body"
                for error in errors
            }
        )
        return error_response("invalid_enquiry", 422, request=request, fields=fields)

    @app.exception_handler(HTTPException)
    async def http_error(request: Request, exc: HTTPException):
        return error_response("http_error", exc.status_code, request=request)

    @app.exception_handler(Exception)
    async def unexpected_error(request: Request, exc: Exception):
        return error_response("internal_error", 500, request=request)

    app.include_router(router)
    for feature_router in additional_routers:
        app.include_router(feature_router)
    return app
