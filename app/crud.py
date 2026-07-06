from fastapi import HTTPException
from sqlalchemy import exc as sa_exc
from sqlmodel import Session, select
from sqlalchemy.orm import selectinload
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
    return session.exec(
        select(models.Factura)
        .where(models.Factura.id == factura_id)
        .options(
            selectinload(models.Factura.detalles),
            selectinload(models.Factura.transacciones)
        )
    ).first()

def get_facturas(session: Session, skip: int = 0, limit: int = 100) -> list[models.Factura]:
    return session.exec(
        select(models.Factura)
        .options(
            selectinload(models.Factura.detalles),
            selectinload(models.Factura.transacciones)
        )
        .offset(skip)
        .limit(limit)
    ).all()

def create_factura(session: Session, factura: models.FacturaCreate) -> models.Factura:
    # Verificar que el cliente existe
    cliente = session.get(models.Cliente, factura.cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")

    # Crear la factura
    db_factura = models.Factura(
        cliente_id=factura.cliente_id,
        categoria=factura.categoria,
        estado=factura.estado
    )
    session.add(db_factura)
    session.commit()
    session.refresh(db_factura)

    # Insertar detalles
    for detalle in factura.detalles:
        db_detalle = models.DetalleFactura(
            descripcion=detalle.descripcion,
            cantidad=detalle.cantidad,
            precio_unitario=detalle.precio_unitario,
            factura_id=db_factura.id
        )
        session.add(db_detalle)

    try:
        session.commit()
        session.refresh(db_factura)
    except sa_exc.IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error al crear la factura o sus detalles")
    return db_factura

def update_factura(session: Session, factura_id: int, factura_data: models.FacturaCreate) -> models.Factura:
    db_factura = get_factura(session, factura_id)
    if not db_factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")

    # Verificar cliente si cambia
    if factura_data.cliente_id != db_factura.cliente_id:
        cliente = session.get(models.Cliente, factura_data.cliente_id)
        if not cliente:
            raise HTTPException(status_code=404, detail="Nuevo cliente no encontrado")

    # Actualizar campos básicos
    db_factura.cliente_id = factura_data.cliente_id
    db_factura.categoria = factura_data.categoria
    db_factura.estado = factura_data.estado

    # Actualizar detalles: eliminar los existentes y crear los nuevos
    for detalle_existente in db_factura.detalles:
        session.delete(detalle_existente)
    session.flush()

    for detalle in factura_data.detalles:
        nuevo_detalle = models.DetalleFactura(
            descripcion=detalle.descripcion,
            cantidad=detalle.cantidad,
            precio_unitario=detalle.precio_unitario,
            factura_id=db_factura.id
        )
        session.add(nuevo_detalle)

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
    # Obtener factura con sus transacciones y detalles cargados para cálculos exactos
    factura = session.get(models.Factura, factura_id)
    if not factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")

    # Validación de saldo si es un pago
    if transaccion.tipo == "pago":
        # Refrescamos para asegurar las relaciones cargadas (detalles y transacciones)
        session.refresh(factura, ["transacciones", "detalles"])
        saldo_pendiente = factura.saldo_pendiente
        if transaccion.monto > saldo_pendiente:
            raise HTTPException(
                status_code=400,
                detail="Saldo sobrante: el monto excede el saldo pendiente de la factura"
            )

    db_trans = models.Transaccion.model_validate(
        transaccion,
        update={"factura_id": factura_id}
    )
    session.add(db_trans)

    try:
        session.commit()
        session.refresh(db_trans)
        # Refrescar la factura para tener la lista de transacciones actualizada
        session.refresh(factura, ["transacciones"])
    except sa_exc.IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error al crear la transacción")

    # Si con este pago se completa el total, actualizar estado de la factura
    if transaccion.tipo == "pago" and factura.saldo_pendiente == 0:
        factura.estado = "pagada"
        session.add(factura)
        session.commit()
        session.refresh(db_trans)  # opcional

    return db_trans

def update_transaccion(session: Session, transaccion_id: int, trans_data: models.TransaccionCreate) -> models.Transaccion:
    db_trans = get_transaccion(session, transaccion_id)
    if not db_trans:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    
    # Guardar valores anteriores para evaluar cambios
    old_tipo = db_trans.tipo
    old_monto = db_trans.monto
    factura = session.get(models.Factura, db_trans.factura_id)
    if not factura:
        raise HTTPException(status_code=404, detail="Factura asociada no encontrada")
    # Asegurar que la factura tenga cargadas sus transacciones y detalles
    session.refresh(factura, ["transacciones", "detalles"])

    update_dict = trans_data.model_dump(exclude_unset=True)
    for key, value in update_dict.items():
        setattr(db_trans, key, value)

    try:
        session.commit()
        session.refresh(db_trans)
        session.refresh(factura, ["transacciones"])
    except sa_exc.IntegrityError:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error al actualizar la transacción")

    # Lógica de cambio de estado si se modifica un pago o se convierte en pago
    # Recalcular saldo pendiente
    if (old_tipo == "pago" or trans_data.tipo == "pago") or old_monto != trans_data.monto:
        if trans_data.tipo == "pago" and factura.saldo_pendiente == 0:
            factura.estado = "pagada"
        else:
            # Si tenía estado pagada pero ya no tiene saldo cero, cambiar a pendiente
            if factura.estado == "pagada" and factura.saldo_pendiente != 0:
                factura.estado = "pendiente"
        session.add(factura)
        session.commit()
        session.refresh(db_trans)

    return db_trans

def delete_transaccion(session: Session, transaccion_id: int) -> models.Transaccion:
    db_trans = get_transaccion(session, transaccion_id)
    if not db_trans:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    factura_id = db_trans.factura_id
    session.delete(db_trans)
    session.commit()
    # Ajustar estado de la factura después de eliminar transacción
    factura = session.get(models.Factura, factura_id)
    if factura:
        session.refresh(factura, ["transacciones", "detalles"])
        if factura.estado == "pagada" and factura.saldo_pendiente != 0:
            factura.estado = "pendiente"
            session.add(factura)
            session.commit()
    return db_trans
#entregado
