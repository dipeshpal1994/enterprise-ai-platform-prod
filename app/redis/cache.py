"""
Redis cache abstraction.
"""

from __future__ import annotations


class InMemoryCache:
    """
    Local cache implementation used until Redis is connected.
    """

    def __init__(self) -> None:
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
    ) -> None:
        """
        Store a cached value.
        """

        self._items[key] = value

    async def delete(
        self,
        key: str,
    ) -> None:
        """
        Delete a cached value.
        """

        self._items.pop(key, None)
