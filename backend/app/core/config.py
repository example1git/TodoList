from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ACCESS_TOKEN_EXP_MIN: int = 30
    REFRESH_TOKEN_EXP_DAYS: int = 7
    ALGORITHM: str = "HS256"

    class Config:
        env_file = "app/core/.env"

settings = Settings()
