from typing import Annotated

from fastapi import APIRouter, Depends, Header, Request, Response
from starlette.concurrency import run_in_threadpool

from sudeo_backend.api.errors import error_response
from sudeo_backend.modules.enquiries.api.dependencies import get_submit_enquiry
from sudeo_backend.modules.enquiries.api.schemas import EnquiryAccepted, EnquiryRequest
from sudeo_backend.modules.enquiries.application.ports import (
    IdempotencyConflict,
    OutboxFull,
    RateLimited,
    StorageUnavailable,
)
from sudeo_backend.modules.enquiries.application.submit import SubmitEnquiry
from sudeo_backend.modules.enquiries.domain.enquiry import InvalidEnquiry

router = APIRouter(tags=["enquiries"])


@router.post(
    "/enquiries",
    response_model=EnquiryAccepted,
    status_code=201,
    summary="Durably accept an enquiry",
    description="Atomic acceptance into the outbox, not confirmation of delivery to an inbox.",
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
        return error_response("invalid_enquiry", 422, fields=list(exc.fields))
    except IdempotencyConflict:
        return error_response("idempotency_conflict", 409)
    except RateLimited:
        result = error_response("rate_limited", 429)
        result.headers["Retry-After"] = "60"
        return result
    except (OutboxFull, StorageUnavailable):
        return error_response("delivery_unavailable", 503)
    except ValueError:
        return error_response("invalid_idempotency_key", 400)
    response.headers["Cache-Control"] = "no-store"
    return EnquiryAccepted(id=receipt.id)
