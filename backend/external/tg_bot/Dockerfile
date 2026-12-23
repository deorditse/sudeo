FROM python:3.13-slim@sha256:608ead88b4be5e5f73e861b3fc7cc07076c9565a907051140a252e4d7be36534 AS build
WORKDIR /opt/app
ENV UV_PYTHON_DOWNLOADS=never UV_LINK_MODE=copy UV_COMPILE_BYTECODE=1
RUN python -m pip install --no-cache-dir uv==0.12.18
COPY pyproject.toml uv.lock ./
COPY src/ ./src/
RUN uv sync --frozen --no-dev --no-editable

FROM python:3.13-slim@sha256:608ead88b4be5e5f73e861b3fc7cc07076c9565a907051140a252e4d7be36534 AS runtime
ARG SOURCE_REVISION
LABEL org.opencontainers.image.title="SUDEO greeting bot" \
      org.opencontainers.image.revision="$SOURCE_REVISION" \
      ru.sudeo.project="sudeo-bot"
ENV PATH="/opt/app/.venv/bin:$PATH" PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY --from=build /opt/app/.venv/ /opt/app/.venv/
WORKDIR /opt/app
USER 10001:10001
HEALTHCHECK --interval=5s --timeout=3s --start-period=10s --retries=6 \
    CMD ["/opt/app/.venv/bin/python", "-c", "from pathlib import Path; import sys; sys.exit(0 if Path('/tmp/sudeo-bot-ready').is_file() else 1)"]
CMD ["/opt/app/.venv/bin/python", "-m", "sudeo_bot.runtime"]
