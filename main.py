from fastapi import FastAPI
from sqlmodel import SQLModel
from app.database import engine
from app.routers import clientes, facturas, transacciones

# Crear todas las tablas
SQLModel.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Clientes, Facturas y Transacciones",
    description="CRUD completo con SQLModel",
    version="2.0.0"
)

app.include_router(clientes.router)
app.include_router(facturas.router)
app.include_router(transacciones.router)

@app.get("/")
def raiz():
    return {"mensaje": "Bienvenido a la API de gestión"}