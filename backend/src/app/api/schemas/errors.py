"""Documented safe error envelope shared by HTTP endpoints."""

from typing import Literal

from pydantic import BaseModel


class ErrorInfo(BaseModel):
    code: str
    message: str
    details: dict[str, list[str]] | None = None


class RequestMetadata(BaseModel):
    id: str
    method: str
    path: str


class ErrorEnvelope(BaseModel):
    success: Literal[False]
    error: ErrorInfo
    request: RequestMetadata
    service: Literal["sudeo-backend"]
    status: int
    fields: list[str] | None = None
