from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Production Crew Scheduler"
    VERSION: str = "1.0.0"
    API_V1_PREFIX: str = "/api/v1"

    SUPABASE_URL: str
    SUPABASE_KEY: str
    SUPABASE_SERVICE_KEY: str

    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"

    GEMINI_API_KEY: str = ""

    class Config:
        env_file = ".env"


settings = Settings()
