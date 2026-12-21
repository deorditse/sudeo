from fastapi.responses import JSONResponse


def error_response(code: str, status: int, **extra):
    return JSONResponse(
        {"error": code, **extra}, status_code=status, headers={"Cache-Control": "no-store"}
    )
