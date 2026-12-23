"""Safe structured HTTP errors; no exception text or submitted values are exposed."""

import re
from uuid import uuid4

from fastapi.responses import JSONResponse


def request_id(scope):
    state = scope.setdefault("state", {})
    if "request_id" not in state:
        state["request_id"] = str(uuid4())
    return state["request_id"]


class RequestMetadataMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        raw = next((v for k, v in scope.get("headers", ()) if k.lower() == b"x-request-id"), b"")
        value = raw.decode("ascii", errors="replace")
        scope.setdefault("state", {})["request_id"] = (
            value if re.fullmatch(r"[A-Za-z0-9._-]{8,64}", value) else str(uuid4())
        )

        async def with_metadata(message):
            if message["type"] == "http.response.start":
                headers = [
                    (k, v) for k, v in message.get("headers", ()) if k.lower() != b"x-request-id"
                ]
                headers.append((b"x-request-id", request_id(scope).encode("ascii")))
                message = {**message, "headers": headers}
            await send(message)

        await self.app(scope, receive, with_metadata)


def error_response(code: str, status: int, *, request=None, **extra):
    scope = request.scope if request is not None else {"type": "http", "method": "", "path": ""}
    identifier = request_id(scope)
    known_paths = {"/api/enquiries", "/api/v1/enquiries", "/health/live", "/health/ready"}
    path = scope.get("path", "")
    fields = [
        f
        for f in extra.get("fields", ())
        if f in {"name", "contact", "service", "task", "page", "submittedAt", "utm", "body"}
    ]
    body = {
        "success": False,
        "error": {
            "code": code,
            "message": "Request could not be completed",
            "details": {"fields": fields} if fields else None,
        },
        "request": {
            "id": identifier,
            "method": scope.get("method", ""),
            "path": path if path in known_paths else "/<unmatched>",
        },
        "service": "sudeo-backend",
        "status": status,
    }
    if fields:
        body["fields"] = fields
    return JSONResponse(
        body, status_code=status, headers={"Cache-Control": "no-store", "X-Request-ID": identifier}
    )
