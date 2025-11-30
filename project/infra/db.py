from alchemical.aio import Alchemical
from config import get_config
import logging

db = Alchemical()

logger = logging.Logger(__name__)

config = get_config()
DB_URL_REDACTED = f"postgresql+asyncpg://{config.DB_USER}:<REDACTED>@{config.DB_HOST}/{config.DB_NAME}"
DB_URL = f"postgresql+asyncpg://{config.DB_USER}:{config.DB_PASS}@{config.DB_HOST}/{config.DB_NAME}"
logger.info(f"DB_URL: {DB_URL_REDACTED}")

db = Alchemical(
    DB_URL,
    engine_options={
        "pool_size": 10,
        "max_overflow": 20,
    },
)
