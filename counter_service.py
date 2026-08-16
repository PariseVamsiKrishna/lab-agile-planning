"""Redis-backed counter service."""

from __future__ import annotations

from typing import Any


class CounterService:
    def __init__(self, redis_client: Any | None = None, key: str = "counter") -> None:
        self.key = key
        if redis_client is not None:
            self.redis = redis_client
            return

        try:
            import redis  # type: ignore
        except ImportError as exc:  # pragma: no cover - exercised only without dependency
            raise RuntimeError("redis package is required when no redis client is provided") from exc

        self.redis = redis.Redis(host="localhost", port=6379, decode_responses=True)

    def get_count(self) -> int:
        value = self.redis.get(self.key)
        if value is None:
            return 0
        if isinstance(value, bytes):
            value = value.decode("utf-8")
        return int(value)

    def increment(self) -> int:
        if hasattr(self.redis, "incr"):
            return int(self.redis.incr(self.key))

        next_value = self.get_count() + 1
        self.redis.set(self.key, next_value)
        return next_value
