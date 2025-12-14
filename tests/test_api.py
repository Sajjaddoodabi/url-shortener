"""Tests for API endpoints."""

import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app


@pytest.fixture
async def client():
    """Create an async test client."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac


@pytest.mark.asyncio
async def test_shorten_url_success(client):
    """Test successful URL shortening."""
    response = await client.post(
        "/shorten",
        json={"original_url": "https://www.example.com"}
    )
    assert response.status_code == 201
    data = response.json()
    assert "short_code" in data
    assert "short_url" in data
    assert "original_url" in data
    assert data["original_url"] == "https://www.example.com/"
    assert len(data["short_code"]) <= 5


@pytest.mark.asyncio
async def test_shorten_url_invalid_format(client):
    """Test that invalid URL format returns 422."""
    response = await client.post(
        "/shorten",
        json={"original_url": "not-a-valid-url"}
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_redirect_to_original_url(client):
    """Test that redirect works for existing short code."""
    # First, create a shortened URL
    shorten_response = await client.post(
        "/shorten",
        json={"original_url": "https://www.example.com"}
    )
    assert shorten_response.status_code == 201
    short_code = shorten_response.json()["short_code"]

    # Then, test the redirect
    redirect_response = await client.get(
        f"/{short_code}",
        follow_redirects=False
    )
    assert redirect_response.status_code == 307
    assert redirect_response.headers["location"] == "https://www.example.com/"


@pytest.mark.asyncio
async def test_redirect_nonexistent_code(client):
    """Test that non-existent short code returns 404."""
    response = await client.get("/nonexistent")
    assert response.status_code == 404
    assert response.json()["detail"] == "URL not found"


@pytest.mark.asyncio
async def test_multiple_urls_get_different_codes(client):
    """Test that different URLs get different short codes."""
    response1 = await client.post(
        "/shorten",
        json={"original_url": "https://www.example.com"}
    )
    response2 = await client.post(
        "/shorten",
        json={"original_url": "https://www.google.com"}
    )

    assert response1.status_code == 201
    assert response2.status_code == 201

    code1 = response1.json()["short_code"]
    code2 = response2.json()["short_code"]

    assert code1 != code2


@pytest.mark.asyncio
async def test_root_endpoint(client):
    """Test the root health check endpoint."""
    response = await client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()
