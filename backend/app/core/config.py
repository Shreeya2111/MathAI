from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Gemma Math Tutor"
    APP_VERSION: str = "0.1.0"

    GEMMA_BACKEND: str = "mock"
    GEMMA_MODEL_ID: str = "google/gemma-4-E2B-it"
    MAX_NEW_TOKENS: int = 1200

    class Config:
        env_file = ".env"


settings = Settings()