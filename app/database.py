from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.config import settings

# Motor de base de datos
# pool_pre_ping verifica conexiones antes de usarlas (evita errores de conexión cerrada)
engine = create_engine(
    settings.database_url,
    pool_pre_ping=True
)

# Fábrica de sesiones - cada request usa su propia sesión
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    """Clase base para todos los modelos SQLAlchemy."""
    pass


def get_db():
    """
    Dependency de FastAPI.
    Crea una sesión para cada request y la cierra al terminar.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    """Crea todas las tablas definidas en los modelos."""
    Base.metadata.create_all(bind=engine)
