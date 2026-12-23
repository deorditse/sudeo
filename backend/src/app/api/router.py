"""Explicit feature registry: register new module routers here."""

from fastapi import APIRouter

from app.api.routers.enquiries import router as enquiries_router
from app.api.routers.health import router as health_router

router = APIRouter()
router.include_router(health_router)
router.include_router(enquiries_router, prefix="/api/v1")
router.include_router(enquiries_router, prefix="/api", include_in_schema=False)
