import fakeredis.aioredis
import httpx
import pytest
import respx

from app.clients.queue_times import QueueTimesClient
from app.core.redis import CacheService
from app.main import create_app
from app.services.queue_times import QueueTimesService


@pytest.fixture
async def fake_redis() -> fakeredis.aioredis.FakeRedis:
    return fakeredis.aioredis.FakeRedis()


@pytest.fixture
async def http_client() -> httpx.AsyncClient:
    async with httpx.AsyncClient(timeout=10.0) as c:
        yield c


@pytest.fixture
async def client(
    fake_redis: fakeredis.aioredis.FakeRedis,
    http_client: httpx.AsyncClient,
) -> httpx.AsyncClient:
    app = create_app()
    cache = CacheService(fake_redis)
    qt_client = QueueTimesClient(http_client, "https://queue-times.com")
    app.state.queue_times_service = QueueTimesService(qt_client, cache)

    transport = httpx.ASGITransport(app=app)  # type: ignore[arg-type]
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


@pytest.fixture
def mock_upstream(respx_mock: respx.MockRouter) -> respx.MockRouter:
    return respx_mock
