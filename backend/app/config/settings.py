from pydantic import BaseSettings

class Settings(BaseSettings):
    MONGODB_URI: 'mongodb+srv://rohan:rohan@cluster0.vty8xmd.mongodb.net/'
    REDIS_HOST: str = 'localhost'
    REDIS_PORT: int = 6379
    JWT_SECRET_KEY: str
    JWT_REFRESH_SECRET_KEY: str
    CORS_ORIGINS: str = 'http://localhost:3000,http://localhost:5173'

    class Config:
        env_file = '.env'
        env_file_encoding = 'utf-8'

settings = Settings()
