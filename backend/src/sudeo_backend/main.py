"""Composition root. Importing the module never opens a DB or SMTP connection."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from starlette.middleware.cors import CORSMiddleware

from sudeo_backend.api.errors import error_response
from sudeo_backend.api.middleware import BoundedJSONMiddleware
from sudeo_backend.api.router import router
from sudeo_backend.core.config import Settings
from sudeo_backend.core.lifespan import application_lifespan
from sudeo_backend.modules.enquiries.application.deliver import DeliverNext
from sudeo_backend.modules.enquiries.application.submit import SubmitEnquiry
from sudeo_backend.modules.enquiries.infrastructure.sqlite import SqliteStore


def create_app(*, store=None, origins=(), worker=None, development=False, additional_routers=()):
    if store is None:
        settings = Settings.from_env()
        store = SqliteStore(settings.enquiries.database_path)
        worker = DeliverNext(store, settings.enquiries.smtp)
        origins, development = settings.origins, settings.development
    app = FastAPI(
        title="SUDEO API",
        version="0.1.0",
        description="Modular backend. Enquiries is the first bounded context.",
        docs_url="/docs" if development else None,
        redoc_url=None,
        openapi_url="/openapi.json" if development else None,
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
    app.state.store = store
    app.state.enquiries = SubmitEnquiry(store)
    app.state.readiness_checks = (store.counts,)

    @app.exception_handler(RequestValidationError)
    async def invalid_request(request: Request, exc: RequestValidationError):
        errors = exc.errors()
        if any(tuple(error["loc"][:2]) == ("header", "Idempotency-Key") for error in errors):
            return error_response("invalid_idempotency_key", 400)
        if any(error["type"] == "json_invalid" for error in errors):
            return error_response("invalid_json", 400)
        allowed = {"name", "contact", "service", "task", "page", "submittedAt", "utm"}
        fields = sorted(
            {
                str(error["loc"][1])
                if len(error["loc"]) > 1 and error["loc"][1] in allowed
                else "body"
                for error in errors
            }
        )
        return error_response("invalid_enquiry", 422, fields=fields)

    app.include_router(router)
    for feature_router in additional_routers:
        app.include_router(feature_router)
    return app
