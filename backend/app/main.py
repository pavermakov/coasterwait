from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from redis.asyncio import Redis

from app.api.v1.router import router as v1_router
from app.clients.queue_times import QueueTimesClient
from app.core.config import settings
from app.core.exceptions import AppError
from app.core.logging import RequestIDMiddleware, configure_logging
from app.core.redis import CacheService
from app.services.queue_times import QueueTimesService


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    configure_logging()

    http_client = httpx.AsyncClient(timeout=10.0)
    redis_client = Redis.from_url(settings.redis_url, decode_responses=False)

    qt_client = QueueTimesClient(http_client, settings.queue_times_base_url)
    cache = CacheService(redis_client)

    app.state.http_client = http_client
    app.state.redis = redis_client
    app.state.queue_times_service = QueueTimesService(qt_client, cache)

    yield

    await http_client.aclose()
    await redis_client.aclose()


def create_app() -> FastAPI:
    app = FastAPI(title="CoasterWait API", lifespan=lifespan)

    app.add_middleware(RequestIDMiddleware)
    app.include_router(v1_router)

    @app.exception_handler(AppError)
    async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": {"code": exc.code, "message": exc.message}},
        )

    return app


app = create_app()
