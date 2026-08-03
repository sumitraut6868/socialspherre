from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    DATABASE_URL: Optional[str] = "postgresql://postgres.ckuvxeauuizitqaqcami:Sumitraut6868@aws-1-ap-northeast-2.pooler.supabase.com:5432/postgres"
    PROJECT_NAME: str = "CodeVerse API"
    API_VERSION: str = "1.0.0"
    SECRET_KEY: str = "secret_key_codeverse_super_secret_12345"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()