from pydantic_settings import BaseSettings, SettingsConfigDict
import os


class Settings(BaseSettings):
    debug: bool = True
    app_env: str = "development"

    model_config = SettingsConfigDict(
        env_file=os.getenv("ENV_FILE", ".env.development"),
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
