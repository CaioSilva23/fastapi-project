"""
Core module - Centraliza configurações e dependências
"""
from mac.core.config import settings, get_settings
from mac.core.logging import setup_logging

# Note: get_db deve ser importado diretamente de mac.core.deps
# para evitar import circular

__all__ = [
    "settings",
    "get_settings",
    "setup_logging",
]
