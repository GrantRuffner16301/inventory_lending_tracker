import os
from pathlib import Path
from dotenv import load_dotenv
project_root = Path(__file__).resolve().parent.parent
env_path = project_root / ".env" # Change to ".env.example" if you want to use the example env file

load_dotenv(dotenv_path=env_path)

class Config:
    JWT_SECRET = os.environ.get("JWT_SECRET")
    try:
        JWT_ACCESS_TTL_SECONDS = int(
            os.environ.get("JWT_ACCESS_TTL_SECONDS", "3600")
        )
    except ValueError as exc:
        raise RuntimeError("JWT_ACCESS_TTL_SECONDS must be a positive integer.") from exc

    if JWT_ACCESS_TTL_SECONDS <= 0:
        raise RuntimeError("JWT_ACCESS_TTL_SECONDS must be a positive integer.")

    DATABASE_URL = os.environ.get("DATABASE_URL")
    APP_ENV_NAME = os.environ.get("APP_ENV_NAME", "unknown-env")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    if not JWT_SECRET:
        raise RuntimeError(
            f"JWT_SECRET is missing. Add JWT_SECRET to your {env_path.name} file."
        )
        
    DEBUG = False
    TESTING = False
    

class DevelopmentConfig(Config):
    DATABASE_URL = os.environ.get("DATABASE_URL")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL or "sqlite:///dev.db"
    DEBUG = True

class TestingConfig(Config):
    DATABASE_URL = os.environ.get("DATABASE_URL")
    if not DATABASE_URL or not DATABASE_URL.strip():
        raise RuntimeError(
            f"DATABASE_URL is missing. Add DATABASE_URL to your {env_path.name} file."
        )
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    TESTING = True
    DEBUG = False


class ProductionConfig(Config):
    DATABASE_URL = os.environ.get("DATABASE_URL")
    if not DATABASE_URL or not DATABASE_URL.strip():
        raise RuntimeError(
            f"DATABASE_URL is missing. Add DATABASE_URL to your {env_path.name} file."
        )
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    DEBUG = False


config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}
