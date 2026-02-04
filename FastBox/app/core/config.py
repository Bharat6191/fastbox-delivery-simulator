from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "FastBox Mystery Delivery System"
    DEBUG: bool = True


settings = Settings()
