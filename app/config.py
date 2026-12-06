from functools import lru_cache
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "local"
    anthropic_api_key: SecretStr
    router_model: str = "claude-haiku-5-5"
    agent_model: str = "claude-sonnet-5-5"
    refund_auto_limit_usd: float = 100.0


@lru_cache
def get_settings() -> Settings:
    return Settings()
