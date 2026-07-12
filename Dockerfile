FROM python:3.14.6-slim AS base

RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq-dev gcc \
    && rm -rf /var/lib/apt/lists/*

COPY --from=ghcr.io/astral-sh/uv:0.6.0 /uv /bin/uv
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy
WORKDIR /server
COPY uv.lock pyproject.toml .python-version ./
RUN uv sync --frozen --no-cache --no-install-project

FROM base AS dev 
COPY . .
EXPOSE 8000
CMD ["sh", "-c", "uv run python src/manage.py migrate && uv run python src/manage.py runserver 0.0.0.0:8000"]
