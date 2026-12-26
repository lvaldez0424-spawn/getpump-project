import os
from dotenv import load_dotenv

# Checkpoint 2: Load environment variables before reading them
load_dotenv()

class Config:
    JWT_SECRET = os.getenv("JWT_SECRET")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    DEBUG = True
    # Checkpoint 3: Use DATABASE_URL if set, otherwise fall back to dev.db
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL") or "sqlite:///dev.db"

class TestingConfig(Config):
    TESTING = True
    # No fallback (or uses TEST_DATABASE_URL / DATABASE_URL)
    SQLALCHEMY_DATABASE_URI = os.getenv("TEST_DATABASE_URL") or os.getenv("DATABASE_URL")

class ProductionConfig(Config):
    DEBUG = False
    # Requires DATABASE_URL, no fallback
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")

config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}