"""
Configuração centralizada do sistema de logging
"""
import sys
from pathlib import Path
from loguru import logger
from mac.core.config import get_settings

settings = get_settings()


def setup_logging():
    """
    Configura o sistema de logging da aplicação
    """
    # Remove handlers padrão
    logger.remove()
    
    # Cria diretório de logs se não existir
    log_dir = Path("./logs")
    log_dir.mkdir(exist_ok=True)
    
    # Formato personalizado
    log_format = (
        "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
        "<level>{level: <8}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> | "
        "<level>{message}</level>"
    )
    
    # Handler para stdout
    logger.add(
        sys.stdout,
        format=log_format,
        level=settings.LOG_LEVEL,
        colorize=True,
    )
    
    # Handler para arquivo (todos os logs)
    logger.add(
        settings.LOG_FILE,
        format=log_format,
        level="DEBUG",
        rotation=settings.LOG_ROTATION,
        retention="10 days",
        compression="zip",
    )
    
    # Handler para arquivo de erros
    logger.add(
        settings.LOG_FILE_ERROR,
        format=log_format,
        level="ERROR",
        rotation=settings.LOG_ROTATION,
        retention="30 days",
        compression="zip",
    )
    
    return logger
