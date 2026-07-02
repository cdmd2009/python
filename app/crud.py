from sqlmodel import Session, select
from . import models

# ---------- CLIENTES ----------
def get_cliente(session: Session, cliente_id: int) -> models.Cliente:
    return session.get(models.Cliente, cliente_id)

def get_clientes(session: Session, skip: int = 0, limit: int = 100) -> list[models.Cliente]:
    return session.exec(select(models.Cliente).offset(skip).limit(limit)).all()

def create_cliente(session: Session, cliente: models.ClienteCreate) -> models.Cliente:
    db_cliente = models.Cliente.from_orm(cliente)  # o models.Cliente(**cliente.dict())
    session.add(db_cliente)
    session.commit()
    session.refresh(db_cliente)
    return db_cliente

def update_cliente(session: Session, cliente_id: int, cliente_data: models.ClienteCreate) -> models.Cliente | None:
    db_cliente = get_cliente(session, cliente_id)
    if db_cliente:
        for key, value in cliente_data.dict().items():
            setattr(db_cliente, key, value)
        session.commit()
        session.refresh(db_cliente)
    return db_cliente

def delete_cliente(session: Session, cliente_id: int) -> models.Cliente | None:
    db_cliente = get_cliente(session, cliente_id)
    if db_cliente:
        session.delete(db_cliente)
        session.commit()
    return db_cliente

# ---------- FACTURAS ----------
def get_factura(session: Session, factura_id: int) -> models.Factura:
    return session.get(models.Factura, factura_id)

def get_facturas(session: Session, skip: int = 0, limit: int = 100) -> list[models.Factura]:
    return session.exec(select(models.Factura).offset(skip).limit(limit)).all()

def create_factura(session: Session, factura: models.FacturaCreate) -> models.Factura:
    db_factura = models.Factura.from_orm(factura)
    session.add(db_factura)
    session.commit()
    session.refresh(db_factura)
    return db_factura

def update_factura(session: Session, factura_id: int, factura_data: models.FacturaCreate) -> models.Factura | None:
    db_factura = get_factura(session, factura_id)
    if db_factura:
        for key, value in factura_data.dict().items():
            setattr(db_factura, key, value)
        session.commit()
        session.refresh(db_factura)
    return db_factura

def delete_factura(session: Session, factura_id: int) -> models.Factura | None:
    db_factura = get_factura(session, factura_id)
    if db_factura:
        session.delete(db_factura)
        session.commit()
    return db_factura

# ---------- TRANSACCIONES ----------
def get_transaccion(session: Session, transaccion_id: int) -> models.Transaccion:
    return session.get(models.Transaccion, transaccion_id)

def get_transacciones(session: Session, skip: int = 0, limit: int = 100) -> list[models.Transaccion]:
    return session.exec(select(models.Transaccion).offset(skip).limit(limit)).all()

def create_transaccion(session: Session, transaccion: models.TransaccionCreate, factura_id: int) -> models.Transaccion:
    db_trans = models.Transaccion(**transaccion.dict(), factura_id=factura_id)
    session.add(db_trans)
    session.commit()
    session.refresh(db_trans)
    return db_trans

def update_transaccion(session: Session, transaccion_id: int, trans_data: models.TransaccionCreate) -> models.Transaccion | None:
    db_trans = get_transaccion(session, transaccion_id)
    if db_trans:
        for key, value in trans_data.dict().items():
            setattr(db_trans, key, value)
        session.commit()
        session.refresh(db_trans)
    return db_trans

def delete_transaccion(session: Session, transaccion_id: int) -> models.Transaccion | None:
    db_trans = get_transaccion(session, transaccion_id)
    if db_trans:
        session.delete(db_trans)
        session.commit()
    return db_trans