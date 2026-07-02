from typing import Optional, List
from sqlmodel import Field, SQLModel, Relationship

# ---------- Transacción ----------
class TransaccionBase(SQLModel):
    monto: float
    tipo: str  # "pago" o "cargo"

class Transaccion(TransaccionBase, table=True):
    __tablename__ = "transacciones"
    id: Optional[int] = Field(default=None, primary_key=True)
    factura_id: int = Field(foreign_key="facturas.id")
    factura: "Factura" = Relationship(back_populates="transacciones")

class TransaccionCreate(TransaccionBase):
    pass

class TransaccionRead(TransaccionBase):
    id: int
    factura_id: int

# ---------- Factura ----------
class FacturaBase(SQLModel):
    descripcion: str
    monto: float

class Factura(FacturaBase, table=True):
    __tablename__ = "facturas"
    id: Optional[int] = Field(default=None, primary_key=True)
    cliente_id: int = Field(foreign_key="clientes.id")
    cliente: "Cliente" = Relationship(back_populates="facturas")
    transacciones: List[Transaccion] = Relationship(back_populates="factura")

class FacturaCreate(FacturaBase):
    cliente_id: int

class FacturaRead(FacturaBase):
    id: int
    cliente_id: int
    transacciones: List[TransaccionRead] = []

# ---------- Cliente ----------
class ClienteBase(SQLModel):
    nombre: str
    email: str

class Cliente(ClienteBase, table=True):
    __tablename__ = "clientes"
    id: Optional[int] = Field(default=None, primary_key=True)
    facturas: List[Factura] = Relationship(back_populates="cliente")

class ClienteCreate(ClienteBase):
    pass

class ClienteRead(ClienteBase):
    id: int
    facturas: List[FacturaRead] = []