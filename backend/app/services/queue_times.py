import json
from typing import Any

from app.clients.queue_times import QueueTimesClient
from app.core.exceptions import UpstreamUnavailable
from app.core.logging import get_logger
from app.core.redis import CacheService
from app.schemas.park import Park, ParkGroup, ParksResponse
from app.schemas.ride import ParkRidesResponse, Ride, RideSummary

logger = get_logger(__name__)

_PARKS_CACHE_KEY = "parks:list:v1"
_PARKS_TTL = 3600
_RIDES_TTL = 300


def _rides_cache_key(park_id: int) -> str:
    return f"park:{park_id}:rides:v1"


class QueueTimesService:
    def __init__(self, client: QueueTimesClient, cache: CacheService) -> None:
        self._client = client
        self._cache = cache

    async def get_parks(self) -> ParksResponse:
        raw = await self._cache.get(_PARKS_CACHE_KEY)
        if raw is not None:
            logger.info("cache_hit", key=_PARKS_CACHE_KEY)
            return _shape_parks(json.loads(raw))

        logger.info("cache_miss", key=_PARKS_CACHE_KEY)
        try:
            raw = await self._client.get_parks()
            await self._cache.set(_PARKS_CACHE_KEY, raw, _PARKS_TTL)
        except UpstreamUnavailable:
            stale = await self._cache.get_stale(_PARKS_CACHE_KEY)
            if stale is not None:
                logger.warning("serving_stale", key=_PARKS_CACHE_KEY)
                return _shape_parks(json.loads(stale))
            raise

        return _shape_parks(json.loads(raw))

    async def get_park_rides(self, park_id: int) -> ParkRidesResponse:
        key = _rides_cache_key(park_id)
        raw = await self._cache.get(key)
        if raw is not None:
            logger.info("cache_hit", key=key)
            return _shape_rides(park_id, json.loads(raw))

        logger.info("cache_miss", key=key)
        try:
            raw = await self._client.get_park_rides(park_id)
            await self._cache.set(key, raw, _RIDES_TTL)
        except UpstreamUnavailable:
            stale = await self._cache.get_stale(key)
            if stale is not None:
                logger.warning("serving_stale", key=key)
                return _shape_rides(park_id, json.loads(stale))
            raise

        return _shape_rides(park_id, json.loads(raw))


def _shape_parks(data: Any) -> ParksResponse:
    parks: list[Park] = []
    for group_data in data:
        group = ParkGroup(id=group_data["id"], name=group_data["name"])
        for park_data in group_data.get("parks", []):
            parks.append(
                Park(
                    id=park_data["id"],
                    name=park_data["name"],
                    country=park_data.get("country", ""),
                    continent=park_data.get("continent", ""),
                    latitude=park_data.get("latitude", 0.0),
                    longitude=park_data.get("longitude", 0.0),
                    timezone=park_data.get("timezone", ""),
                    group=group,
                )
            )
    return ParksResponse(parks=parks)


def _shape_rides(park_id: int, data: Any) -> ParkRidesResponse:
    rides: list[Ride] = []

    for land in data.get("lands", []):
        land_id: int = land["id"]
        land_name: str = land["name"]
        for r in land.get("rides", []):
            rides.append(_make_ride(r, land_id=land_id, land_name=land_name))

    for r in data.get("rides", []):
        rides.append(_make_ride(r, land_id=None, land_name=None))

    open_waits = [r.wait_time for r in rides if r.is_open]
    avg_wait_open = sum(open_waits) / len(open_waits) if open_waits else None
    max_wait = max((r.wait_time for r in rides), default=0)
    last_updated_values = [r.last_updated for r in rides if r.last_updated]
    last_updated = max(last_updated_values) if last_updated_values else ""

    summary = RideSummary(
        rides_total=len(rides),
        rides_open=len([r for r in rides if r.is_open]),
        rides_closed=len([r for r in rides if not r.is_open]),
        avg_wait_open=avg_wait_open,
        max_wait=max_wait,
        last_updated=last_updated,
    )

    return ParkRidesResponse(park_id=park_id, summary=summary, rides=rides)


def _make_ride(data: Any, *, land_id: int | None, land_name: str | None) -> Ride:
    return Ride(
        id=int(data["id"]),
        name=str(data["name"]),
        land_id=land_id,
        land_name=land_name,
        is_open=bool(data.get("is_open", False)),
        wait_time=int(data.get("wait_time", 0)),
        last_updated=str(data.get("last_updated", "")),
    )
