from fastapi import APIRouter

from app.schemas.transacciones import Transaccion
from proyecto_fastapi.app.repository import transacciones_db

router_transacciones = APIRouter()


# VER TRANSACCIONES
@router_transacciones.get("/transacciones")
def listar_transacciones():
    return transacciones_db


# CREAR TRANSACCION
@router_transacciones.post("/transacciones")
def crear_transaccion(transaccion: Transaccion):

    transacciones_db.append(transaccion)

    return {
        "mensaje": "Transacción Hecha",
        "transaccion": transaccion
    }