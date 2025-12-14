"""Pydantic schemas for request/response validation."""

from pydantic import BaseModel, HttpUrl


class ShortenRequest(BaseModel):
    """Request schema for URL shortening."""

    original_url: HttpUrl


class ShortenResponse(BaseModel):
    """Response schema for shortened URL."""

    short_code: str
    short_url: str
    original_url: str
