from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Archivo SQLite local; se crea solo la primera vez que arranca la API
    DATABASE_PATH: str = "cosecha.db"

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )


settings = Settings()
