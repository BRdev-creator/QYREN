from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    nvidia_api_key: str = ""
    qyren_model: str = "nvidia/nemotron-3-nano-30b-a3b"
    nvidia_base_url: str = "https://integrate.api.nvidia.com/v1"
    frontend_origin: str = "http://localhost:5173"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


settings = Settings()
