from typing import Annotated

from fastapi import APIRouter, Depends, Header, Request, Response
from starlette.concurrency import run_in_threadpool

from app.api.dependencies.enquiries import get_submit_enquiry
from app.api.errors import error_response
from app.api.schemas.enquiries import EnquiryAccepted, EnquiryRequest
from app.api.schemas.errors import ErrorEnvelope
from app.use_cases.enquiries.submit import SubmitEnquiry
from domain.enquiries.entities import InvalidEnquiry
from domain.services.enquiries import (
    IdempotencyConflict,
    OutboxFull,
    RateLimited,
    StorageUnavailable,
)

router = APIRouter(tags=["enquiries"])


@router.post(
    "/enquiries",
    response_model=EnquiryAccepted,
    status_code=201,
    summary="Durably accept an enquiry",
    description="Atomic acceptance into the outbox, not confirmation of delivery to an inbox.",
    responses={status: {"model": ErrorEnvelope} for status in (400, 409, 413, 415, 422, 429, 503)},
)
async def accept(
    payload: EnquiryRequest,
    request: Request,
    response: Response,
    submit: Annotated[SubmitEnquiry, Depends(get_submit_enquiry)],
    idempotency_key: Annotated[str, Header(alias="Idempotency-Key", min_length=8, max_length=128)],
):
    try:
        receipt = await run_in_threadpool(
            submit.execute,
            payload.model_dump(by_alias=True),
            idempotency_key,
            request.client.host if request.client else "unknown",
        )
    except InvalidEnquiry as exc:
        return error_response("invalid_enquiry", 422, request=request, fields=list(exc.fields))
    except IdempotencyConflict:
        return error_response("idempotency_conflict", 409, request=request)
    except RateLimited:
        result = error_response("rate_limited", 429, request=request)
        result.headers["Retry-After"] = "60"
        return result
    except (OutboxFull, StorageUnavailable):
        return error_response("delivery_unavailable", 503, request=request)
    except ValueError:
        return error_response("invalid_idempotency_key", 400, request=request)
    response.headers["Cache-Control"] = "no-store"
    return EnquiryAccepted(id=receipt.id)
