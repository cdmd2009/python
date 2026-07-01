from fastapi import FastAPI
from app.database import engine, Base
from app.routers import clientes, facturas, transacciones

# Crea todas las tablas en la BD (si no existen)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API de Clientes, Facturas y Transacciones",
    description="CRUD completo con relaciones",
    version="1.0.0"
)

# Incluir los routers
app.include_router(clientes.router)
app.include_router(facturas.router)
app.include_router(transacciones.router)

@app.get("/")
def raiz():
    return {"mensaje": "Bienvenido a la API de gestión"}