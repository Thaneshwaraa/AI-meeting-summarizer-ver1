from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    GROQ_API_KEY: str
    GROQ_MODEL: str

    # .env lives in the project root, so it works regardless of launch directory
    model_config = SettingsConfigDict(env_file=Path(__file__).parent.parent / ".env")


settings = Settings()
