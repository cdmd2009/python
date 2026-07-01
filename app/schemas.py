from pydantic import BaseModel
from typing import List, Optional

class TransaccionBase(BaseModel):
    monto: float
    tipo: str

class TransaccionCreate(TransaccionBase):
    pass

class Transaccion(TransaccionBase):
    id: int
    factura_id: int
    class Config:
        orm_mode = True

class FacturaBase(BaseModel):
    descripcion: str
    monto: float

class FacturaCreate(FacturaBase):
    cliente_id: int

class Factura(FacturaBase):
    id: int
    cliente_id: int
    transacciones: List[Transaccion] = []
    class Config:
        orm_mode = True

class ClienteBase(BaseModel):
    nombre: str
    email: str

class ClienteCreate(ClienteBase):
    pass

class Cliente(ClienteBase):
    id: int
    facturas: List[Factura] = []
    class Config:
        orm_mode = True