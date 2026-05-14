import json

import httpx
import pytest
import respx

from app.clients.queue_times import QueueTimesClient
from app.core.exceptions import UpstreamNotFound, UpstreamUnavailable

BASE_URL = "https://queue-times.com"
PARKS_URL = f"{BASE_URL}/parks.json"
RIDES_URL = f"{BASE_URL}/parks/101/queue_times.json"


@pytest.fixture
async def qt_client(http_client: httpx.AsyncClient) -> QueueTimesClient:
    return QueueTimesClient(http_client, BASE_URL)


@pytest.mark.asyncio
async def test_get_parks_returns_bytes(
    qt_client: QueueTimesClient,
    mock_upstream: respx.MockRouter,
) -> None:
    payload = [{"id": 1, "name": "Group", "parks": []}]
    mock_upstream.get(PARKS_URL).mock(
        return_value=httpx.Response(200, content=json.dumps(payload).encode())
    )

    result = await qt_client.get_parks()
    assert json.loads(result) == payload


@pytest.mark.asyncio
async def test_404_raises_upstream_not_found(
    qt_client: QueueTimesClient,
    mock_upstream: respx.MockRouter,
) -> None:
    mock_upstream.get(RIDES_URL).mock(return_value=httpx.Response(404))

    with pytest.raises(UpstreamNotFound):
        await qt_client.get_park_rides(101)


@pytest.mark.asyncio
async def test_5xx_raises_upstream_unavailable_after_retries(
    qt_client: QueueTimesClient,
    mock_upstream: respx.MockRouter,
) -> None:
    mock_upstream.get(PARKS_URL).mock(return_value=httpx.Response(503))

    with pytest.raises(UpstreamUnavailable):
        await qt_client.get_parks()


@pytest.mark.asyncio
async def test_retry_succeeds_on_third_attempt(
    qt_client: QueueTimesClient,
    mock_upstream: respx.MockRouter,
) -> None:
    payload = [{"id": 1, "name": "Group", "parks": []}]
    route = mock_upstream.get(PARKS_URL).mock(
        side_effect=[
            httpx.Response(503),
            httpx.Response(503),
            httpx.Response(200, content=json.dumps(payload).encode()),
        ]
    )

    result = await qt_client.get_parks()
    assert route.call_count == 3
    assert json.loads(result) == payload
