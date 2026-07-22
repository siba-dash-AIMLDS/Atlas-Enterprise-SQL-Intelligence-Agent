from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Application Settings
    """

    app_name: str = "Project Atlas"

    app_version: str = "1.0.0"

    environment: str = "development"

    database_url: str = "sqlite:///data/atlas.db"

    openai_api_key: str = ""

    llm_model: str = "gpt-5"

    log_level: str = "INFO"

    vector_db: str = "faiss"

    #vector_db: str = "chromadb"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


@lru_cache
def get_settings():
    return Settings()


settings = get_settings()