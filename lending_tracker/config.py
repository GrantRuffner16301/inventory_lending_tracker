import os
from pathlib import Path
from dotenv import load_dotenv
project_root = Path(__file__).resolve().parent.parent
env_path = project_root / ".env" # Use this line if you want to load the actual env file
# env_path = project_root / ".env.example"  # Remove the starting # to use the example env file

load_dotenv(dotenv_path=env_path)

class Config:
    JWT_SECRET = os.environ.get("JWT_SECRET")
    DATABASE_URL = os.environ.get("DATABASE_URL")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    if not JWT_SECRET:
        raise RuntimeError(
            f"JWT_SECRET is missing. Add JWT_SECRET to your {env_path.name} file."
        )
        
    if not SQLALCHEMY_DATABASE_URI:
        raise RuntimeError(
            f"DATABASE_URL is missing. Add DATABASE_URL to your {env_path.name} file."
            )

    DEBUG = False
    TESTING = False
    

class DevelopmentConfig(Config):
    DATABASE_URL = os.environ.get("DATABASE_URL")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    DEBUG = True

class TestingConfig(Config):
    DATABASE_URL = os.environ.get("DATABASE_URL")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    TESTING = True
    DEBUG = False


class ProductionConfig(Config):
    DEBUG = False


config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}
