
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "ClearDues"
    environment: str = "development"
    secret_key: str = "change-me-in-production"
    access_token_expire_minutes: int = 60
    database_url: str = "sqlite:///./cleardues.db"
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:3000"
    upload_dir: str = "./uploads"
    max_upload_mb: int = 15
    seed_demo: bool = True
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
