"""Redis repository for URL storage and counter management."""

import redis.asyncio as redis
from app.config import settings


class RedisRepository:
    """Async Redis repository for managing URL shortening operations."""

    def __init__(self):
        self.redis_client: redis.Redis | None = None

    async def connect(self) -> None:
        """Establish connection to Redis server."""
        self.redis_client = await redis.from_url(
            settings.REDIS_URL,
            encoding="utf-8",
            decode_responses=True
        )

    async def disconnect(self) -> None:
        """Close Redis connection."""
        if self.redis_client:
            await self.redis_client.close()

    async def get_next_id(self) -> int:
        """
        Get the next sequential ID using atomic INCR operation.

        Returns:
            Next unique integer ID
        """
        if not self.redis_client:
            raise RuntimeError("Redis client not connected")
        return await self.redis_client.incr("url_counter")

    async def save_url(self, short_code: str, original_url: str) -> None:
        """
        Save URL mapping to Redis.

        Args:
            short_code: The Base62 encoded short code
            original_url: The original long URL
        """
        if not self.redis_client:
            raise RuntimeError("Redis client not connected")
        await self.redis_client.set(f"url:{short_code}", original_url)

    async def get_url(self, short_code: str) -> str | None:
        """
        Retrieve original URL from short code.

        Args:
            short_code: The Base62 encoded short code

        Returns:
            Original URL if found, None otherwise
        """
        if not self.redis_client:
            raise RuntimeError("Redis client not connected")
        return await self.redis_client.get(f"url:{short_code}")


# Global repository instance
redis_repo = RedisRepository()
