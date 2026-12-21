"""Guarded local entrypoint. Imports and --help do not construct runtime resources."""

import argparse


def main():
    parser = argparse.ArgumentParser(description="Run the SUDEO FastAPI application")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("port must be between 1 and 65535")
    import uvicorn

    uvicorn.run(
        "app.api.api:create_app",
        factory=True,
        host=args.host,
        port=args.port,
        proxy_headers=False,
        access_log=False,
    )


if __name__ == "__main__":
    main()
