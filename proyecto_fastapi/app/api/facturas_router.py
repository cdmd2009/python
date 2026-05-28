from fastapi import APIRouter

from app.schemas.facturas import Factura
from proyecto_fastapi.app.repository import facturas_db

router_facturas = APIRouter()


# VER FACTURAS
@router_facturas.get("/facturas")
def listar_facturas():
    return facturas_db


# CREAR FACTURA
@router_facturas.post("/facturas")
def crear_factura(factura: Factura):

    facturas_db.append(factura)

    return {
        "mensaje": "Facturacion hecha",
        "factura": factura
    }