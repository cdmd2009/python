from sqlalchemy.orm import Session
from . import models, schemas

# ========== CLIENTES ==========
def get_cliente(db: Session, cliente_id: int):
    return db.query(models.Cliente).filter(models.Cliente.id == cliente_id).first()

def get_clientes(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Cliente).offset(skip).limit(limit).all()

def create_cliente(db: Session, cliente: schemas.ClienteCreate):
    db_cliente = models.Cliente(**cliente.model_dump())
    db.add(db_cliente)
    db.commit()
    db.refresh(db_cliente)
    return db_cliente

def update_cliente(db: Session, cliente_id: int, cliente: schemas.ClienteCreate):
    db_cliente = get_cliente(db, cliente_id)
    if db_cliente:
        update_data = cliente.model_dump()
        for key, value in update_data.items():
            setattr(db_cliente, key, value)
        db.commit()
        db.refresh(db_cliente)
    return db_cliente

def delete_cliente(db: Session, cliente_id: int):
    db_cliente = get_cliente(db, cliente_id)
    if db_cliente:
        db.delete(db_cliente)
        db.commit()
    return db_cliente


# ========== FACTURAS ==========
def get_factura(db: Session, factura_id: int):
    return db.query(models.Factura).filter(models.Factura.id == factura_id).first()

def get_facturas(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Factura).offset(skip).limit(limit).all()

def create_factura(db: Session, factura: schemas.FacturaCreate):
    db_factura = models.Factura(**factura.model_dump())
    db.add(db_factura)
    db.commit()
    db.refresh(db_factura)
    return db_factura

def update_factura(db: Session, factura_id: int, factura: schemas.FacturaCreate):
    db_factura = get_factura(db, factura_id)
    if db_factura:
        update_data = factura.model_dump()
        for key, value in update_data.items():
            setattr(db_factura, key, value)
        db.commit()
        db.refresh(db_factura)
    return db_factura

def delete_factura(db: Session, factura_id: int):
    db_factura = get_factura(db, factura_id)
    if db_factura:
        db.delete(db_factura)
        db.commit()
    return db_factura


# ========== TRANSACCIONES ==========
def get_transaccion(db: Session, transaccion_id: int):
    return db.query(models.Transaccion).filter(models.Transaccion.id == transaccion_id).first()

def get_transacciones(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Transaccion).offset(skip).limit(limit).all()

def create_transaccion(db: Session, transaccion: schemas.TransaccionCreate, factura_id: int):
    db_trans = models.Transaccion(**transaccion.model_dump(), factura_id=factura_id)
    db.add(db_trans)
    db.commit()
    db.refresh(db_trans)
    return db_trans

def update_transaccion(db: Session, transaccion_id: int, transaccion: schemas.TransaccionCreate):
    db_trans = get_transaccion(db, transaccion_id)
    if db_trans:
        update_data = transaccion.model_dump()
        for key, value in update_data.items():
            setattr(db_trans, key, value)
        db.commit()
        db.refresh(db_trans)
    return db_trans

def delete_transaccion(db: Session, transaccion_id: int):
    db_trans = get_transaccion(db, transaccion_id)
    if db_trans:
        db.delete(db_trans)
        db.commit()
    return db_trans