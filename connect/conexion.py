# Annotated permite combinar un tipo de dato con metadatos extra (como dependencias de FastAPI)
from typing import Annotated

# Depends le indica a FastAPI que debe ejecutar una función antes de entrar al endpoint
from fastapi import Depends

# Herramientas de SQLAlchemy para crear la conexión y manejar sesiones con la base de datos
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

# 1. CADENA DE CONEXIÓN (URL)
# Define el motor, el driver, las credenciales y el destino de la base de datos:
# - postgresql+psycopg : Usa PostgreSQL mediante el driver moderno psycopg (v3)
# - admin:admin123     : Usuario y contraseña configurados en PostgreSQL
# - localhost:5432     : Servidor local y puerto estándar de PostgreSQL
# - db_inventario      : Nombre de la base de datos (debe existir previamente en PostgreSQL)
SQLALCHEMY_DATABASE_URL = "postgresql+psycopg://admin:admin123@localhost:5432/db_inventario"

# 2. MOTOR DE BASE DE DATOS (ENGINE)
# Es el núcleo que gestiona el pool de conexiones reales hacia PostgreSQL.
# Nota: A diferencia de SQLite, PostgreSQL soporta múltiples hilos por defecto,
# por eso no se necesita connect_args={"check_same_thread": False}.
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# 3. FÁBRICA DE SESIONES (SESSIONMAKER)
# Crea una plantilla para generar sesiones independientes por cada petición HTTP:
# - autocommit=False : Obliga a confirmar los cambios manualmente con db.commit()
# - autoflush=False  : Evita enviar consultas parciales a la BD antes de hacer commit
# - bind=engine      : Vincula estas sesiones al motor de PostgreSQL creado arriba
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. CLASE BASE PARA MODELOS
# Todos tus modelos (como Product) heredarán de esta clase.
# SQLAlchemy la usa para registrar todas las tablas en Base.metadata y crearlas con create_all().
class Base(DeclarativeBase):
    pass

# 5. GENERADOR DE SESIÓN POR PETICIÓN (DEPENDENCIA)
# Abre una conexión limpia cuando llega una petición a la API y garantiza cerrarla al terminar,
# incluso si ocurre un error dentro del endpoint.
def get_db():
    db = SessionLocal()  # Abre una nueva sesión
    try:
        yield db         # Entrega la sesión al endpoint para que haga sus consultas
    finally:
        db.close()       # Cierra la conexión siempre al finalizar la respuesta

# 6. ATAJO DE INYECCIÓN DE DEPENDENCIAS
# Crea un tipo reutilizable para escribir `db: DbDep` en tus endpoints
# en lugar de repetir `db: Session = Depends(get_db)` en cada ruta.
DbDep = Annotated[Session, Depends(get_db)]

