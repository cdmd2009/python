from pydantic import BaseModel
from datetime import datetime

from app.schemas.clientes import Cliente


class CreacionFactura(BaseModel):
    fecha: datetime = datetime.now()
    cliente: Cliente
    valortotal: float


class Factura(CreacionFactura):
    id: int