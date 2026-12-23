from fastapi import APIRouter, Request
from starlette.concurrency import run_in_threadpool

from app.api.errors import error_response

router = APIRouter(tags=["health"])


@router.get("/health/live")
async def live():
    return {"status": "alive"}


@router.get("/health/ready")
async def ready(request: Request):
    try:
        for check in request.app.state.readiness_checks:
            await run_in_threadpool(check)
    except Exception:
        return error_response("unavailable", 503, request=request)
    return {"status": "ready"}
