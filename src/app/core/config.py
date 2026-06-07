from pydantic_settings import BaseSettings, SettingsConfigDict


class AppConfig(BaseSettings):
    APP_VERSION: str = "0.1.0"
    PROJECT_DESC: str = "Сервис заказа пиццы"
    PROJECT_NAME: str = "Pizza Time Service"
    LOGGER_NAME: str = "app_logger"
    LOG_LEVEL: str = "DEBUG"
    TIMEZONE: str = "Europe/Moscow"

    model_config = SettingsConfigDict(case_sensitive=True)


class DBConfig(BaseSettings):
    URL: str

    model_config = SettingsConfigDict(env_prefix="DB_", case_sensitive=True)


class ApiConfig(BaseSettings):
    api: str = "/api"


class ApiV1Config(BaseSettings):
    v1: str = "/v1"
    user: str = "/user"
    pizza: str = "/pizza"
    order: str = "/order"


class Settings(BaseSettings):
    db_cfg: DBConfig = DBConfig(URL="sqlite+aiosqlite:///./pizza.db")  # pyright: ignore[reportCallIssue]
    app_cfg: AppConfig = AppConfig()  # pyright: ignore[reportCallIssue]
    api_cfg: ApiConfig = ApiConfig()  # pyright: ignore[reportCallIssue]
    api_v1_cfg: ApiV1Config = ApiV1Config()  # pyright: ignore[reportCallIssue]


settings = Settings()