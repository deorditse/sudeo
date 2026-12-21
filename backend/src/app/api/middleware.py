"""Bounded JSON boundary applied explicitly to registered enquiry paths."""

from starlette.datastructures import Headers
from starlette.requests import Request

from app.api.errors import error_response


class BoundedJSONMiddleware:
    def __init__(self, app, *, origins, paths, limit=32768):
        self.app, self.origins, self.paths, self.limit = app, origins, paths, limit

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or scope["method"] != "POST" or scope["path"] not in self.paths:
            await self.app(scope, receive, send)
            return
        headers = Headers(scope=scope)
        if headers.get("origin") and headers["origin"] not in self.origins:
            await error_response("origin_not_allowed", 403, request=Request(scope))(
                scope, receive, send
            )
            return
        if headers.get("content-type", "").split(";", 1)[0].strip().lower() != "application/json":
            await error_response("json_required", 415, request=Request(scope))(scope, receive, send)
            return
        body = bytearray()
        while True:
            part = await receive()
            if part["type"] == "http.disconnect":
                return
            chunk = part.get("body", b"")
            if len(body) + len(chunk) > self.limit:
                await error_response("body_too_large", 413, request=Request(scope))(
                    scope, receive, send
                )
                return
            body.extend(chunk)
            if not part.get("more_body", False):
                break
        delivered = False

        async def buffered_receive():
            nonlocal delivered
            if not delivered:
                delivered = True
                return {"type": "http.request", "body": bytes(body), "more_body": False}
            return await receive()

        await self.app(scope, buffered_receive, send)
