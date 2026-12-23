FROM python:3.13-slim@sha256:608ead88b4be5e5f73e861b3fc7cc07076c9565a907051140a252e4d7be36534 AS build
WORKDIR /opt/app
ENV UV_PYTHON_DOWNLOADS=never UV_LINK_MODE=copy UV_COMPILE_BYTECODE=1
RUN python -m pip install --no-cache-dir uv==0.12.18
COPY pyproject.toml uv.lock README.md ./
COPY src/ ./src/
RUN uv sync --frozen --no-dev --no-editable

FROM python:3.13-slim@sha256:608ead88b4be5e5f73e861b3fc7cc07076c9565a907051140a252e4d7be36534 AS runtime
ARG SOURCE_REVISION
LABEL org.opencontainers.image.title="SUDEO backend" \
      org.opencontainers.image.revision="$SOURCE_REVISION" \
      ru.sudeo.project="sudeo-backend"
ENV PATH="/opt/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 \
    SUDEO_ENV=production SUDEO_DATABASE_PATH=/var/lib/sudeo/enquiries.sqlite3
COPY --from=build /opt/app/.venv/ /opt/app/.venv/
RUN mkdir -p /var/lib/sudeo && chown 10001:10001 /var/lib/sudeo
WORKDIR /opt/app
USER 10001:10001
VOLUME ["/var/lib/sudeo"]
EXPOSE 8000
HEALTHCHECK --interval=5s --timeout=3s --start-period=10s --retries=6 \
    CMD ["/opt/app/.venv/bin/python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health/ready', timeout=2).close()"]
CMD ["/opt/app/.venv/bin/uvicorn", "app.api.api:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000", "--no-access-log", "--no-proxy-headers"]
