import os


def get_required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


class Config:
    SECRET_KEY = get_required_env("JWT_SECRET")
    DATABASE = get_required_env("DATABASE_PATH")
    BASELINE_DB = "baseline.db"
    CACHE_TYPE = "SimpleCache"
    CACHE_DEFAULT_TIMEOUT = 60
    RATELIMIT_STORAGE_URI = "memory://"

class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.abspath(Config.DATABASE)
    BASELINE_DATABASE_URI = "sqlite:///" + os.path.abspath(Config.BASELINE_DB)


class ProductionConfig(Config):
    DEBUG = False


class TestingConfig(Config):
    TESTING = True
    DATABASE = "recipes-test.db"

