"""
Cache adapters.
"""

from __future__ import annotations

import importlib
import json
from typing import Any, Protocol, cast

from app.core.config import settings


class CacheBackend(Protocol):
    """
    Async cache backend contract.
    """

    async def get(
        self,
        key: str,
    ) -> object | None:
        """
        Retrieve a cached value.
        """

    async def set(
        self,
        key: str,
        value: object,
        *,
        ttl_seconds: int | None = None,
    ) -> None:
        """
        Store a cached value.
        """

    async def delete(
        self,
        key: str,
    ) -> None:
        """
        Delete a cached value.
        """

    async def close(self) -> None:
        """
        Release backend resources.
        """


class InMemoryCache:
    """
    Local cache implementation used when Redis is unavailable.
    """

    def __init__(self) -> None:
        """
        Initialize an empty process-local cache.
        """
        self._items: dict[str, object] = {}

    async def get(
        self,
        key: str,
    ) -> object | None:
        """
        Retrieve a cached value.
        """

        return self._items.get(key)

    async def set(
        self,
        key: str,
        value: object,
        *,
        ttl_seconds: int | None = None,
    ) -> None:
        """
        Store a cached value.
        """

        _ = ttl_seconds
        self._items[key] = value

    async def delete(
        self,
        key: str,
    ) -> None:
        """
        Delete a cached value.
        """

        self._items.pop(key, None)

    async def close(self) -> None:
        """
        Release backend resources.
        """


class RedisCache:
    """
    Redis-backed cache adapter.

    The dependency is loaded dynamically so the application remains runnable in
    minimal local mode without installing optional infrastructure packages.
    """

    def __init__(
        self,
        url: str,
    ) -> None:
        """
        Initialize the Redis client from a connection URL.
        """
        redis_module = importlib.import_module("redis.asyncio")
        self._client: Any = redis_module.from_url(url, decode_responses=True)

    async def get(
        self,
        key: str,
    ) -> object | None:
        """
        Retrieve a JSON value from Redis.
        """

        value = await self._client.get(key)

        if value is None:
            return None

        return cast(object, json.loads(value))

    async def set(
        self,
        key: str,
        value: object,
        *,
        ttl_seconds: int | None = None,
    ) -> None:
        """
        Store a JSON value in Redis.
        """

        await self._client.set(
            key,
            json.dumps(value),
            ex=ttl_seconds,
        )

    async def delete(
        self,
        key: str,
    ) -> None:
        """
        Delete a Redis key.
        """

        await self._client.delete(key)

    async def close(self) -> None:
        """
        Close the Redis client.
        """

        await self._client.aclose()


def create_cache() -> CacheBackend:
    """
    Create the best available cache backend for the current environment.
    """

    if not settings.redis_enabled:
        return InMemoryCache()

    try:
        return RedisCache(settings.effective_redis_url)
    except (ImportError, OSError, RuntimeError):
        return InMemoryCache()
