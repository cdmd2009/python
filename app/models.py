from typing import Optional, List
from datetime import datetime
from sqlmodel import Field, SQLModel, Relationship

# ---------- Transacción ----------
class TransaccionBase(SQLModel):
    monto: float
    tipo: str  # "pago" o "cargo"
    # NUEVO: campo opcional para notas adicionales
    notas: Optional[str] = Field(default=None, max_length=500)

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
    # NUEVOS CAMPOS
    categoria: str = "general"  # valor por defecto
    estado: str = "pendiente"   # pendiente, pagada, cancelada

class Factura(FacturaBase, table=True):
    __tablename__ = "facturas"
    id: Optional[int] = Field(default=None, primary_key=True)
    cliente_id: int = Field(foreign_key="clientes.id")
    cliente: "Cliente" = Relationship(back_populates="facturas")
    # Relación con cascada: al borrar factura, borra sus transacciones
    transacciones: List["Transaccion"] = Relationship(
        back_populates="factura",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )

class FacturaCreate(FacturaBase):
    cliente_id: int

class FacturaRead(FacturaBase):
    id: int
    cliente_id: int
    transacciones: List[TransaccionRead] = []

# ---------- Cliente ----------
class ClienteBase(SQLModel):
    nombre: str
    email: str = Field(unique=True, index=True)
    # NUEVOS CAMPOS
    telefono: str = Field(default="")
    direccion: Optional[str] = Field(default=None, max_length=300)

class Cliente(ClienteBase, table=True):
    __tablename__ = "clientes"
    id: Optional[int] = Field(default=None, primary_key=True)
    # Relación con cascada: al borrar cliente, borra sus facturas (y en cadena sus transacciones)
    facturas: List["Factura"] = Relationship(
        back_populates="cliente",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )

class ClienteCreate(ClienteBase):
    pass

class ClienteRead(ClienteBase):
    id: int
    facturas: List[FacturaRead] = []

#cambio 1