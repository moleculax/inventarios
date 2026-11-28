from fastapi import FastAPI
from connect.conexion import Base, engine
from routers import productRouters
from models import productModel  # Registra el modelo Product antes de crear las tablas

# Crea las tablas en PostgreSQL si no existen
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Inventarios API",
    description="API para la gestión de inventarios utilizando FastAPI y SQLAlchemy",
    version="1.0.0",
    contact={
        "name": "Emilio Gomez",
        "email": "moleculax@gmail.com",
    },
)


@app.get("/", tags=["Inicio"])
def inicio():
    return {"Inventarios": "Proyecto de inventarios con FastAPI y SQLAlchemy"}

# ====== Incluir el router de productos
app.include_router(productRouters.router)

# ==============================================

