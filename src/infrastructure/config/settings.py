from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
   
    DB_USER: str
    DB_PASSWORD: str
    DB_HOST: str
    DB_PORT: int = 5433 
    DB_NAME: str
    REFRESH_TOKEN_DURATION_DAYS : int = 15
    ACCESS_TOKEN_DURATION_MINUTES : int = 30

    
    @property
    def DATABASE_URL(self) -> str:
        
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()