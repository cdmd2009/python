from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)
    email = Column(String, unique=True, index=True)

    facturas = relationship("Factura", back_populates="cliente", cascade="all, delete-orphan")


class Factura(Base):
    __tablename__ = "facturas"

    id = Column(Integer, primary_key=True, index=True)
    descripcion = Column(String)
    monto = Column(Float)
    cliente_id = Column(Integer, ForeignKey("clientes.id"))

    cliente = relationship("Cliente", back_populates="facturas")
    transacciones = relationship("Transaccion", back_populates="factura", cascade="all, delete-orphan")


class Transaccion(Base):
    __tablename__ = "transacciones"

    id = Column(Integer, primary_key=True, index=True)
    monto = Column(Float)
    tipo = Column(String)  # "pago" o "cargo"
    factura_id = Column(Integer, ForeignKey("facturas.id"))

    factura = relationship("Factura", back_populates="transacciones")