"""API routes for URL shortening service."""

from fastapi import APIRouter, HTTPException, status
from fastapi.responses import RedirectResponse

from app.repositories.redis_repo import redis_repo
from app.schemas import ShortenRequest, ShortenResponse
from app.services.shortener import URLShortenerService

router = APIRouter()
shortener_service = URLShortenerService(redis_repo)


@router.post("/shorten", response_model=ShortenResponse, status_code=status.HTTP_201_CREATED)
async def shorten_url(request: ShortenRequest) -> ShortenResponse:
    """
    Shorten a URL.

    Args:
        request: ShortenRequest containing the original URL

    Returns:
        ShortenResponse with short code, short URL, and original URL

    Raises:
        HTTPException: 422 if URL format is invalid (handled by Pydantic)
        HTTPException: 503 if Redis is unavailable
    """
    try:
        return await shortener_service.create_short_url(str(request.original_url))
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Service temporarily unavailable"
        ) from e


@router.get("/{short_code}")
async def redirect_to_url(short_code: str) -> RedirectResponse:
    """
    Redirect to the original URL from a short code.

    Args:
        short_code: The Base62 encoded short code

    Returns:
        RedirectResponse (307) to the original URL

    Raises:
        HTTPException: 404 if short code not found
        HTTPException: 503 if Redis is unavailable
    """
    try:
        original_url = await shortener_service.get_original_url(short_code)

        if original_url is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="URL not found"
            )

        return RedirectResponse(url=original_url, status_code=status.HTTP_307_TEMPORARY_REDIRECT)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Service temporarily unavailable"
        ) from e
