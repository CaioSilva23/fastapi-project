"""
Script para inicializar o banco de dados criando todas as tabelas
"""
from pathlib import Path
from mac.db.session import engine, Base
from mac.db.models.car import Car  # Importa modelo para registrar na Base


def init_db():
    """Cria todas as tabelas no banco de dados"""
    print("🔧 Iniciando banco de dados...")
    
    # Cria diretório de logs se não existir
    log_dir = Path("./logs")
    log_dir.mkdir(exist_ok=True)
    print("✓ Diretório de logs criado")
    
    # Cria todas as tabelas
    Base.metadata.create_all(bind=engine)
    print("✓ Tabelas criadas com sucesso!")
    
    # Verifica tabelas criadas
    from sqlalchemy import inspect
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print(f"✓ Tabelas no banco: {', '.join(tables)}")


if __name__ == "__main__":
    init_db()

