from typing import Any

from redis.asyncio import Redis


class CacheService:
    def __init__(self, redis: "Redis[Any]") -> None:  # type: ignore[type-arg]
        self._redis = redis

    async def get(self, key: str) -> bytes | None:
        value: bytes | None = await self._redis.get(key)
        return value

    async def get_stale(self, key: str) -> bytes | None:
        stale_key = f"{key}:stale"
        value: bytes | None = await self._redis.get(stale_key)
        return value

    async def set(self, key: str, value: bytes, ttl: int) -> None:
        stale_key = f"{key}:stale"
        await self._redis.set(key, value, ex=ttl)
        await self._redis.set(stale_key, value)
