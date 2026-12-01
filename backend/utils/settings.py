from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    API_VERSION: str = "v1"
    class Config:
        env_file = '.env'


settings = Settings()