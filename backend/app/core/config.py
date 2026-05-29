from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Gemma Math Tutor"
    APP_VERSION: str = "0.1.0"

    # Options: mock, gemini, vertex_maas_gemma4
    GEMMA_BACKEND: str = "mock"

    # Gemini fallback
    GEMINI_API_KEY: str | None = None
    GEMINI_MODEL: str = "gemini-3.5-flash"

    # Gemma 4 MaaS through Vertex AI
    VERTEX_PROJECT_ID: str | None = None
    VERTEX_LOCATION: str = "global"
    VERTEX_MAAS_MODEL: str = "google/gemma-4-26b-a4b-it-maas"

    MAX_NEW_TOKENS: int = 1200

    class Config:
        env_file = ".env"


settings = Settings()