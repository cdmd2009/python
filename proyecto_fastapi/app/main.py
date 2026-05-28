from fastapi import FastAPI

from proyecto_fastapi.app.api.clientes_router import router_clientes
from proyecto_fastapi.app.api.facturas_router import router_facturas
from proyecto_fastapi.app.api.transacciones_router import router_transacciones

app = FastAPI()


@app.get("/")
def root():
    return {"mensaje": "API funcionando"}


# ROUTERS

app.include_router(router_clientes)
app.include_router(router_facturas)
app.include_router(router_transacciones)