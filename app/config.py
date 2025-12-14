from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings using pydantic-settings for configuration management."""

    REDIS_URL: str = "redis://localhost:6379"
    BASE_URL: str = "http://localhost:8000"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
