import os
from urllib.parse import quote_plus


class Config:
    DEBUG = False
    CONFIG = os.environ.get("PORT")
    DB_HOST = os.environ.get("DB_HOST")
    DB_NAME = os.environ.get("DB_NAME")
    DB_USER = os.environ.get("DB_USER")
    DB_PASS = quote_plus(str(os.environ.get("DB_PASS")))
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY")
    TOKEN_EXPIRE_DAYS = os.environ.get("JWT_EXPIRE_DAYS")

class DevConfig(Config):
    DEBUG = True

class ProdConfig(Config):
    DEBUG = False


config_dict = {
    "dev": DevConfig,
    "prod": ProdConfig,
}
