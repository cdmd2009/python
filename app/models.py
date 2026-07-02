from typing import Optional, List
from datetime import datetime
from sqlmodel import Field, SQLModel, Relationship

# ---------- Cliente ----------
class ClienteBase(SQLModel):
    nombre: str
    email: str = Field(unique=True, index=True)
    telefono: str = Field(default="")
    direccion: Optional[str] = Field(default=None, max_length=300)
    fecha_registro: datetime = Field(default_factory=datetime.utcnow)

class Cliente(ClienteBase, table=True):
    __tablename__ = "clientes"
    id: Optional[int] = Field(default=None, primary_key=True)
    facturas: List["Factura"] = Relationship(
        back_populates="cliente",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )

class ClienteCreate(ClienteBase):
    pass

class ClienteRead(ClienteBase):
    id: int
    facturas: List["FacturaRead"] = []
    class Config:
        from_attributes = True


# ---------- Detalle de Factura ----------
class DetalleFacturaBase(SQLModel):
    descripcion: str
    cantidad: int = 1
    precio_unitario: float

class DetalleFactura(DetalleFacturaBase, table=True):
    __tablename__ = "detalles_factura"
    id: Optional[int] = Field(default=None, primary_key=True)
    factura_id: int = Field(foreign_key="facturas.id", ondelete="CASCADE")
    factura: "Factura" = Relationship(back_populates="detalles")

class DetalleFacturaCreate(DetalleFacturaBase):
    pass

class DetalleFacturaRead(DetalleFacturaBase):
    id: int
    factura_id: int
    class Config:
        from_attributes = True


# ---------- Transacción ----------
class TransaccionBase(SQLModel):
    monto: float
    tipo: str  # "pago" o "cargo"
    notas: Optional[str] = Field(default=None, max_length=500)

class Transaccion(TransaccionBase, table=True):
    __tablename__ = "transacciones"
    id: Optional[int] = Field(default=None, primary_key=True)
    factura_id: int = Field(foreign_key="facturas.id", ondelete="CASCADE")
    factura: "Factura" = Relationship(back_populates="transacciones")

class TransaccionCreate(TransaccionBase):
    pass

class TransaccionRead(TransaccionBase):
    id: int
    factura_id: int
    class Config:
        from_attributes = True


# ---------- Factura ----------
class FacturaBase(SQLModel):
    categoria: str = "general"
    estado: str = "pendiente"

class Factura(FacturaBase, table=True):
    __tablename__ = "facturas"
    id: Optional[int] = Field(default=None, primary_key=True)
    cliente_id: int = Field(foreign_key="clientes.id", ondelete="CASCADE")
    cliente: "Cliente" = Relationship(back_populates="facturas")
    transacciones: List["Transaccion"] = Relationship(
        back_populates="factura",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )
    detalles: List["DetalleFactura"] = Relationship(
        back_populates="factura",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )

    @property
    def total(self) -> float:
        return sum(detalle.cantidad * detalle.precio_unitario for detalle in self.detalles)

    @property
    def total_pagado(self) -> float:
        return sum(t.monto for t in self.transacciones if t.tipo == "pago")

    @property
    def saldo_pendiente(self) -> float:
        return self.total - self.total_pagado

class FacturaCreate(FacturaBase):
    cliente_id: int
    detalles: List["DetalleFacturaCreate"]

class FacturaRead(FacturaBase):
    id: int
    cliente_id: int
    detalles: List["DetalleFacturaRead"] = []
    transacciones: List["TransaccionRead"] = []
    total: float = 0.0
    total_pagado: float = 0.0
    saldo_pendiente: float = 0.0
    class Config:
        from_attributes = True