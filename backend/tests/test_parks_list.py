import json

import httpx
import pytest
import respx

UPSTREAM_PARKS = [
    {
        "id": 1,
        "name": "Six Flags Group",
        "parks": [
            {
                "id": 101,
                "name": "Six Flags Magic Mountain",
                "country": "United States",
                "continent": "North America",
                "latitude": "34.4247",
                "longitude": "-118.5974",
                "timezone": "America/Los_Angeles",
            }
        ],
    },
    {
        "id": 2,
        "name": "Merlin Group",
        "parks": [
            {
                "id": 202,
                "name": "Alton Towers",
                "country": "United Kingdom",
                "continent": "Europe",
                "latitude": 52.9833,
                "longitude": -1.8897,
                "timezone": "Europe/London",
            }
        ],
    },
]


@pytest.mark.asyncio
async def test_parks_shape_and_group_denormalized(
    client: httpx.AsyncClient,
    mock_upstream: respx.MockRouter,
) -> None:
    mock_upstream.get("https://queue-times.com/parks.json").mock(
        return_value=httpx.Response(200, content=json.dumps(UPSTREAM_PARKS).encode())
    )

    response = await client.get("/v1/parks")

    assert response.status_code == 200
    data = response.json()
    parks = data["parks"]
    assert len(parks) == 2

    mm = parks[0]
    assert mm["id"] == 101
    assert mm["name"] == "Six Flags Magic Mountain"
    assert mm["group"] == {"id": 1, "name": "Six Flags Group"}
    assert isinstance(mm["latitude"], float)
    assert isinstance(mm["longitude"], float)
    assert mm["latitude"] == pytest.approx(34.4247)

    at = parks[1]
    assert at["group"] == {"id": 2, "name": "Merlin Group"}
    assert isinstance(at["latitude"], float)


@pytest.mark.asyncio
async def test_parks_cache_hit_skips_upstream(
    client: httpx.AsyncClient,
    mock_upstream: respx.MockRouter,
) -> None:
    route = mock_upstream.get("https://queue-times.com/parks.json").mock(
        return_value=httpx.Response(200, content=json.dumps(UPSTREAM_PARKS).encode())
    )

    await client.get("/v1/parks")
    await client.get("/v1/parks")

    assert route.call_count == 1


@pytest.mark.asyncio
async def test_parks_upstream_5xx_empty_cache_returns_502(
    client: httpx.AsyncClient,
    mock_upstream: respx.MockRouter,
) -> None:
    mock_upstream.get("https://queue-times.com/parks.json").mock(
        return_value=httpx.Response(503)
    )

    response = await client.get("/v1/parks")

    assert response.status_code == 502
    body = response.json()
    assert body["error"]["code"] == "upstream_unavailable"


@pytest.mark.asyncio
async def test_parks_upstream_5xx_with_stale_cache_returns_200(
    client: httpx.AsyncClient,
    mock_upstream: respx.MockRouter,
    fake_redis: object,
) -> None:
    from app.core.redis import CacheService

    cache = CacheService(fake_redis)  # type: ignore[arg-type]
    raw = json.dumps(UPSTREAM_PARKS).encode()
    await cache.set("parks:list:v1", raw, ttl=1)

    mock_upstream.get("https://queue-times.com/parks.json").mock(
        return_value=httpx.Response(503)
    )

    response = await client.get("/v1/parks")
    assert response.status_code == 200
    data = response.json()
    assert len(data["parks"]) == 2
