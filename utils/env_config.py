from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    QWEN_API_URL: str | None = None
    QWEN_API_KEY: str | None = None
    WHISPER_MODEL: str = 'small'
    class Config:
        env_file = '.env'

settings = Settings()
