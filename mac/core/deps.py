"""
Dependências compartilhadas da aplicação
"""
from typing import Generator
from sqlalchemy.orm import Session
from mac.db.session import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    Dependency para injeção de sessão do banco de dados.
    
    Yields:
        Session: Sessão do SQLAlchemy
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
