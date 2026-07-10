import os
from functools import lru_cache
from pathlib import Path


class Settings:
  def __init__(self) -> None:
    self.postgres_user = os.environ["POSTGRES_USER"]
    self.postgres_password = os.environ["POSTGRES_PASSWORD"]
    self.postgres_db = os.environ["POSTGRES_DB"]
    self.postgres_host = os.environ["POSTGRES_HOST"]
    self.postgres_port = os.environ.get("PGPORT", "5432")
    self.redis_url = os.environ.get("REDIS_URL", "redis://backend-redis:6379/0")
    self.cors_origins = [
      "http://localhost:3000",
      "http://127.0.0.1:3000",
    ]
    self.storage_dir = Path(__file__).resolve().parent.parent / "storage" / "files"
    self.storage_dir.mkdir(parents=True, exist_ok=True)

  @property
  def db_url(self) -> str:
    return (
      f"postgresql+asyncpg://{self.postgres_user}:"
      f"{self.postgres_password}@{self.postgres_host}:"
      f"{self.postgres_port}/{self.postgres_db}"
    )


@lru_cache
def get_settings() -> Settings:
  return Settings()
