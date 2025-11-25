from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    PROJECT_NAME: str = "E-commerce Analytics API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"

    # Database
    DATABASE_URL: str = "sqlite:///./test.db"

    # Redis for Celery
    REDIS_URL: str = "redis://localhost:6379/0"

    # External APIs
    AMAZON_API_KEY: Optional[str] = None
    SHOPIFY_API_KEY: Optional[str] = None

    class Config:
        env_file = ".env"


settings = Settings()
