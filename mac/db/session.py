from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from mac.core.config import get_settings

settings = get_settings()

# Cria o engine com base na URL do banco de dados
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {},
    pool_pre_ping=True,  # verifica conexões inativas automaticamente
)

# Sessão de conexão com o banco
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para todos os modelos ORM
Base = declarative_base()

