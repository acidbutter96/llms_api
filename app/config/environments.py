import os

from dotenv import load_dotenv
from pydantic import BaseSettings, validator

load_dotenv()


class Environments(BaseSettings):
    API_PREFIX = "/api"
    DEBUG: bool | None = None
    VERSION = "0.0.1"
    PROJECT_NAME: str = "LLMs API"
    PROJECT_DESCRIPTION: str = (
        "API for managing and performing inference "
        "with LLMs"
    )
    ALLOWED_HOSTS: list[str] = ["*"]
    ENV: str | None = "Local"

    DATABASE_URL: str = "sqlite:///./db.sqlite3"
    MONGO_URI: str | None = None
    SENTENCE_MODEL: str = "all-MiniLM-L6-v2"

    LOG_LEVEL: str = "INFO"
    LOG_HTTP_URL: str | None = None
    LOG_MAX_BYTES: int = 5 * 1024 * 1024
    LOG_BACKUP_COUNT: int = 5

    @validator("MONGO_URI", pre=True)
    def assemble_mongo_connection(cls, v: str | None) -> str:
        if isinstance(v, str):
            return v
        return os.getenv("MONGO_URI")


env = Environments()
