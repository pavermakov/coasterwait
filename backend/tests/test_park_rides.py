import json

import httpx
import pytest
import respx

UPSTREAM_RIDES = {
    "lands": [
        {
            "id": 10,
            "name": "Thrill Zone",
            "rides": [
                {
                    "id": 1,
                    "name": "Superman",
                    "is_open": True,
                    "wait_time": 45,
                    "last_updated": "2024-01-01T12:00:00",
                },
                {
                    "id": 2,
                    "name": "Batman",
                    "is_open": False,
                    "wait_time": 0,
                    "last_updated": "2024-01-01T11:00:00",
                },
            ],
        }
    ],
    "rides": [
        {
            "id": 3,
            "name": "Standalone Ride",
            "is_open": True,
            "wait_time": 20,
            "last_updated": "2024-01-01T13:00:00",
        },
    ],
}

PARK_ID = 101
URL = f"https://queue-times.com/parks/{PARK_ID}/queue_times.json"


@pytest.mark.asyncio
async def test_rides_flattens_lands_and_top_level(
    client: httpx.AsyncClient,
    mock_upstream: respx.MockRouter,
) -> None:
    mock_upstream.get(URL).mock(
        return_value=httpx.Response(200, content=json.dumps(UPSTREAM_RIDES).encode())
    )

    response = await client.get(f"/v1/parks/{PARK_ID}/rides")
    assert response.status_code == 200
    data = response.json()
    assert data["park_id"] == PARK_ID
    assert len(data["rides"]) == 3


@pytest.mark.asyncio
async def test_rides_land_ids_assigned_correctly(
    client: httpx.AsyncClient,
    mock_upstream: respx.MockRouter,
) -> None:
    mock_upstream.get(URL).mock(
        return_value=httpx.Response(200, content=json.dumps(UPSTREAM_RIDES).encode())
    )

    response = await client.get(f"/v1/parks/{PARK_ID}/rides")
    data = response.json()
    rides = {r["id"]: r for r in data["rides"]}

    assert rides[1]["land_id"] == 10
    assert rides[1]["land_name"] == "Thrill Zone"
    assert rides[2]["land_id"] == 10
    assert rides[3]["land_id"] is None
    assert rides[3]["land_name"] is None


@pytest.mark.asyncio
async def test_rides_summary_aggregates(
    client: httpx.AsyncClient,
    mock_upstream: respx.MockRouter,
) -> None:
    mock_upstream.get(URL).mock(
        return_value=httpx.Response(200, content=json.dumps(UPSTREAM_RIDES).encode())
    )

    response = await client.get(f"/v1/parks/{PARK_ID}/rides")
    summary = response.json()["summary"]

    assert summary["rides_total"] == 3
    assert summary["rides_open"] == 2
    assert summary["rides_closed"] == 1
    assert summary["avg_wait_open"] == pytest.approx((45 + 20) / 2)
    assert summary["max_wait"] == 45
    assert summary["last_updated"] == "2024-01-01T13:00:00"


@pytest.mark.asyncio
async def test_avg_wait_open_null_when_all_closed(
    client: httpx.AsyncClient,
    mock_upstream: respx.MockRouter,
) -> None:
    all_closed = {
        "lands": [],
        "rides": [
            {
                "id": 1,
                "name": "Ride A",
                "is_open": False,
                "wait_time": 0,
                "last_updated": "2024-01-01T10:00:00",
            },
        ],
    }
    mock_upstream.get(URL).mock(
        return_value=httpx.Response(200, content=json.dumps(all_closed).encode())
    )

    response = await client.get(f"/v1/parks/{PARK_ID}/rides")
    summary = response.json()["summary"]
    assert summary["avg_wait_open"] is None


@pytest.mark.asyncio
async def test_rides_cache_hit(
    client: httpx.AsyncClient,
    mock_upstream: respx.MockRouter,
) -> None:
    route = mock_upstream.get(URL).mock(
        return_value=httpx.Response(200, content=json.dumps(UPSTREAM_RIDES).encode())
    )

    await client.get(f"/v1/parks/{PARK_ID}/rides")
    await client.get(f"/v1/parks/{PARK_ID}/rides")

    assert route.call_count == 1


@pytest.mark.asyncio
async def test_rides_upstream_5xx_empty_cache_returns_502(
    client: httpx.AsyncClient,
    mock_upstream: respx.MockRouter,
) -> None:
    mock_upstream.get(URL).mock(return_value=httpx.Response(503))

    response = await client.get(f"/v1/parks/{PARK_ID}/rides")
    assert response.status_code == 502
    assert response.json()["error"]["code"] == "upstream_unavailable"


@pytest.mark.asyncio
async def test_rides_upstream_5xx_stale_cache_returns_200(
    client: httpx.AsyncClient,
    mock_upstream: respx.MockRouter,
    fake_redis: object,
) -> None:
    from app.core.redis import CacheService

    cache = CacheService(fake_redis)  # type: ignore[arg-type]
    raw = json.dumps(UPSTREAM_RIDES).encode()
    await cache.set(f"park:{PARK_ID}:rides:v1", raw, ttl=1)

    mock_upstream.get(URL).mock(return_value=httpx.Response(503))

    response = await client.get(f"/v1/parks/{PARK_ID}/rides")
    assert response.status_code == 200
    assert len(response.json()["rides"]) == 3


@pytest.mark.asyncio
async def test_rides_upstream_404_returns_404(
    client: httpx.AsyncClient,
    mock_upstream: respx.MockRouter,
) -> None:
    mock_upstream.get(URL).mock(return_value=httpx.Response(404))

    response = await client.get(f"/v1/parks/{PARK_ID}/rides")
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "not_found"
