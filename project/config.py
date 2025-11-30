import os
from functools import lru_cache
from pathlib import Path
from dotenv import load_dotenv
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from infra.config_manager import Config

environment = os.getenv("ENV", "dev")

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parent
env_file_path = PROJECT_ROOT / f".env.{environment}"

if not env_file_path.exists():
    raise FileNotFoundError(f"Environment file not found: {env_file_path}")

load_dotenv(dotenv_path=env_file_path)

@lru_cache
def get_config() -> Config:
    # cant import on top beacuase Config won't populate
    from infra.config_manager import DevConfig, ProdConfig

    if environment == "dev":
        return DevConfig()
    elif environment == "prod":
        return ProdConfig()
    else:
        raise ValueError(f"Invalid environment: {environment}")