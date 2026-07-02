from fastapi import HTTPException
from sqlalchemy import exc as sa_exc
from sqlmodel import Session, select
from . import models

# ========== CLIENTES ==========
def get_cliente(session: Session, cliente_id: int) -> models.Cliente | None:
    return session.get(models.Cliente, cliente_id)

def get_clientes(session: Session, skip: int = 0, limit: int = 100) -> list[models.Cliente]:
    return session.exec(select(models.Cliente).offset(skip).limit(limit)).all()

def create_cliente(session: Session, cliente: models.ClienteCreate) -> models.Cliente:
    db_cliente = models.Cliente.model_validate(cliente)
    session.add(db_cliente)
    try:
        session.commit()
        session.refresh(db_cliente)
    except sa_exc.IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="El email ya está registrado")
    return db_cliente

def update_cliente(session: Session, cliente_id: int, cliente_data: models.ClienteCreate) -> models.Cliente:
    db_cliente = get_cliente(session, cliente_id)
    if not db_cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    update_dict = cliente_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(db_cliente, key, value)
    try:
        session.commit()
        session.refresh(db_cliente)
    except sa_exc.IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error al actualizar (posible email duplicado)")
    return db_cliente

def delete_cliente(session: Session, cliente_id: int) -> models.Cliente:
    db_cliente = get_cliente(session, cliente_id)
    if not db_cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    session.delete(db_cliente)
    session.commit()
    return db_cliente


# ========== FACTURAS ==========
def get_factura(session: Session, factura_id: int) -> models.Factura | None:
    return session.get(models.Factura, factura_id)

def get_facturas(session: Session, skip: int = 0, limit: int = 100) -> list[models.Factura]:
    return session.exec(select(models.Factura).offset(skip).limit(limit)).all()

def create_factura(session: Session, factura: models.FacturaCreate) -> models.Factura:
    # Verificar que el cliente existe
    cliente = session.get(models.Cliente, factura.cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")

    db_factura = models.Factura.model_validate(factura)
    session.add(db_factura)
    try:
        session.commit()
        session.refresh(db_factura)
    except sa_exc.IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error al crear la factura")
    return db_factura

def update_factura(session: Session, factura_id: int, factura_data: models.FacturaCreate) -> models.Factura:
    db_factura = get_factura(session, factura_id)
    if not db_factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")

    # Si cambia el cliente, verificar que el nuevo exista
    if factura_data.cliente_id != db_factura.cliente_id:
        cliente = session.get(models.Cliente, factura_data.cliente_id)
        if not cliente:
            raise HTTPException(status_code=404, detail="Nuevo cliente no encontrado")

    update_dict = factura_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(db_factura, key, value)
    try:
        session.commit()
        session.refresh(db_factura)
    except sa_exc.IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error al actualizar la factura")
    return db_factura

def delete_factura(session: Session, factura_id: int) -> models.Factura:
    db_factura = get_factura(session, factura_id)
    if not db_factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")
    session.delete(db_factura)
    session.commit()
    return db_factura


# ========== TRANSACCIONES ==========
def get_transaccion(session: Session, transaccion_id: int) -> models.Transaccion | None:
    return session.get(models.Transaccion, transaccion_id)

def get_transacciones(session: Session, skip: int = 0, limit: int = 100) -> list[models.Transaccion]:
    return session.exec(select(models.Transaccion).offset(skip).limit(limit)).all()

def create_transaccion(session: Session, transaccion: models.TransaccionCreate, factura_id: int) -> models.Transaccion:
    # Verificar que la factura existe
    factura = session.get(models.Factura, factura_id)
    if not factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")

    db_trans = models.Transaccion.model_validate(
        transaccion,
        update={"factura_id": factura_id}  # <-- ESTO ES LO QUE FALTA
    )
    session.add(db_trans)
    try:
        session.commit()
        session.refresh(db_trans)
    except sa_exc.IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error al crear la transacción")
    return db_trans

def update_transaccion(session: Session, transaccion_id: int, trans_data: models.TransaccionCreate) -> models.Transaccion:
    db_trans = get_transaccion(session, transaccion_id)
    if not db_trans:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    update_dict = trans_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(db_trans, key, value)
    try:
        session.commit()
        session.refresh(db_trans)
    except sa_exc.IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error al actualizar la transacción")
    return db_trans

def delete_transaccion(session: Session, transaccion_id: int) -> models.Transaccion:
    db_trans = get_transaccion(session, transaccion_id)
    if not db_trans:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    session.delete(db_trans)
    session.commit()
    return db_trans