"""URL shortening service with business logic."""

from app.config import settings
from app.repositories.redis_repo import RedisRepository
from app.schemas import ShortenResponse
from app.services.base62 import encode


class URLShortenerService:
    """Service for creating and retrieving shortened URLs."""

    def __init__(self, redis_repo: RedisRepository):
        self.redis_repo = redis_repo

    async def create_short_url(self, original_url: str) -> ShortenResponse:
        """
        Create a shortened URL from an original URL.

        Args:
            original_url: The original long URL to shorten

        Returns:
            ShortenResponse with short code, short URL, and original URL
        """
        # Get next sequential ID from Redis
        next_id = await self.redis_repo.get_next_id()

        # Encode to Base62
        short_code = encode(next_id)

        # Save mapping to Redis
        await self.redis_repo.save_url(short_code, original_url)

        # Build full short URL
        short_url = f"{settings.BASE_URL}/{short_code}"

        return ShortenResponse(
            short_code=short_code,
            short_url=short_url,
            original_url=original_url
        )

    async def get_original_url(self, short_code: str) -> str | None:
        """
        Retrieve the original URL from a short code.

        Args:
            short_code: The Base62 encoded short code

        Returns:
            Original URL if found, None otherwise
        """
        return await self.redis_repo.get_url(short_code)
