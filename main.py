from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

@app.get("/")
def root():
    return {"Hola mundo"}


lista_clientes = []

class Cliente(BaseModel):
    id:int
    nombre:str
    edad:int
    descripcion:str
@app.get("/clientes")
def listar_clientes():
    return {"Clientes": lista_clientes}

@app.post("/clientes")
def crear_clientes(datos_cliente : Cliente):
    lista_clientes.append(datos_cliente)
    return {"mensaje":"Cliente creado"}

@app.get("/cliente/{cliente_id}")
def obtener_cliente(cliente_id: int):
    for cliente in lista_clientes:
        if cliente.id == cliente_id:
            return cliente
    return {"error" : "Cliente no encontrado"}
