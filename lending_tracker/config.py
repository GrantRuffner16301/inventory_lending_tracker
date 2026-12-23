import os

from dotenv import load_dotenv


load_dotenv()


class Config:
    APP_NAME = os.environ.get("APP_NAME", "Lending Tracker")
    JWT_SECRET = os.environ.get("JWT_SECRET")
    DATABASE_URL = os.environ.get("DATABASE_URL")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class DevelopmentConfig(Config):
    DATABASE_URL = os.environ.get("DATABASE_URL") or "sqlite:///dev.db"
    SQLALCHEMY_DATABASE_URI = DATABASE_URL


class TestingConfig(Config):
    DATABASE_URL = os.environ.get("DATABASE_URL")
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    TESTING = True


class ProductionConfig(Config):
    pass


config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}
