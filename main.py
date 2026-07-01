from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(title="API Clientes")

# Modelos Pydantic (esquemas)
class Cliente(BaseModel):
    id: int
    nombre: str
    email: str

class Factura(BaseModel):
    id: int
    cliente_id: int
    monto: float
    descripcion: str

class Transaccion(BaseModel):
    id: int
    factura_id: int
    monto: float
    tipo: str  # "pago" o "cargo"

# Almacenamiento en memoria (listas)
clientes_db = []
facturas_db = []
transacciones_db = []
id_cliente = 0
id_factura = 0
id_transaccion = 0

# --- Clientes ---
@app.post("/clientes/", response_model=Cliente)
def crear_cliente(cliente: Cliente):
    global id_cliente
    id_cliente += 1
    cliente.id = id_cliente
    clientes_db.append(cliente)
    return cliente

@app.get("/clientes/", response_model=list[Cliente])
def listar_clientes():
    return clientes_db

@app.get("/clientes/{cliente_id}", response_model=Cliente)
def obtener_cliente(cliente_id: int):
    for c in clientes_db:
        if c.id == cliente_id:
            return c
    raise HTTPException(status_code=404, detail="Cliente no encontrado")

@app.put("/clientes/{cliente_id}", response_model=Cliente)
def actualizar_cliente(cliente_id: int, cliente_actualizado: Cliente):
    for idx, c in enumerate(clientes_db):
        if c.id == cliente_id:
            cliente_actualizado.id = cliente_id
            clientes_db[idx] = cliente_actualizado
            return cliente_actualizado
    raise HTTPException(status_code=404, detail="Cliente no encontrado")

@app.delete("/clientes/{cliente_id}")
def eliminar_cliente(cliente_id: int):
    for idx, c in enumerate(clientes_db):
        if c.id == cliente_id:
            clientes_db.pop(idx)
            return {"mensaje": "Cliente eliminado"}
    raise HTTPException(status_code=404, detail="Cliente no encontrado")