from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    admin_username: str
    admin_password: str
    jwt_secret: str
    product_service_url: str
    order_service_url: str

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings: Settings = Settings()  # type: ignore[call-arg]
