"""
Test configuration - uses mock Supabase client
"""
from pydantic_settings import BaseSettings


class TestSettings(BaseSettings):
    PROJECT_NAME: str = "Production Crew Scheduler (Test)"
    VERSION: str = "1.0.0"
    API_V1_PREFIX: str = "/api/v1"

    SUPABASE_URL: str = "http://localhost:54321"
    SUPABASE_KEY: str = "test-anon-key"
    SUPABASE_SERVICE_KEY: str = "test-service-key"

    JWT_SECRET: str = "test-jwt-secret-for-development-only"
    JWT_ALGORITHM: str = "HS256"

    GEMINI_API_KEY: str = ""

    class Config:
        env_file = ".env.test"


settings = TestSettings()
