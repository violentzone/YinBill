from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=('../.env', '.env'))

    # Below are default
    API_VERSION: str = "v1"


settings = Settings()