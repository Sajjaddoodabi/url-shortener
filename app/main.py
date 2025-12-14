"""FastAPI application entry point."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import router
from app.repositories.redis_repo import redis_repo


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup and shutdown events.

    Handles Redis connection lifecycle.
    """
    # Startup: Connect to Redis
    await redis_repo.connect()
    yield
    # Shutdown: Disconnect from Redis
    await redis_repo.disconnect()


app = FastAPI(
    title="URL Shortener API",
    description="A simple URL shortening service using FastAPI and Redis",
    version="1.0.0",
    lifespan=lifespan
)

# Include API routes
app.include_router(router)


@app.get("/")
async def root():
    """Health check endpoint."""
    return {"message": "URL Shortener API is running"}
