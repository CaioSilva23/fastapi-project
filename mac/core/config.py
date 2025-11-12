"""
Configurações centralizadas da aplicação
"""
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Configurações da aplicação"""
    
    # FastAPI
    APP_NAME: str = "API de Carros"
    APP_VERSION: str = "2.0.0"
    FASTAPI_HOST: str = '0.0.0.0'
    FASTAPI_PORT: int = 8080
    FASTAPI_RELOAD: bool = False
    FASTAPI_ACCESS_LOG: bool = False
    FASTAPI_ROOT_PATH: str = ""
    
    # Database
    DATABASE_URL: str = 'sqlite:///./foo.db'
    
    # CORS
    CORS_ORIGINS: list[str] = ["*"]
    CORS_CREDENTIALS: bool = True
    CORS_METHODS: list[str] = ["*"]
    CORS_HEADERS: list[str] = ["*"]
    
    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "./logs/app.log"
    LOG_FILE_ERROR: str = "./logs/error.log"
    LOG_ROTATION: str = "500 MB"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """
    Retorna instância única de Settings (singleton)
    """
    return Settings()


# Instância global para compatibilidade
settings = get_settings()
