from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, schemas
from ..database import SessionLocal

router = APIRouter(prefix="/transacciones", tags=["Transacciones"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/{factura_id}", response_model=schemas.Transaccion)
def crear_transaccion(
    factura_id: int,
    transaccion: schemas.TransaccionCreate,
    db: Session = Depends(get_db)
):
    return crud.create_transaccion(db, transaccion, factura_id)

@router.get("/", response_model=list[schemas.Transaccion])
def listar_transacciones(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_transacciones(db, skip=skip, limit=limit)

@router.get("/{transaccion_id}", response_model=schemas.Transaccion)
def obtener_transaccion(transaccion_id: int, db: Session = Depends(get_db)):
    trans = crud.get_transaccion(db, transaccion_id)
    if not trans:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    return trans

@router.put("/{transaccion_id}", response_model=schemas.Transaccion)
def actualizar_transaccion(transaccion_id: int, transaccion: schemas.TransaccionCreate, db: Session = Depends(get_db)):
    trans_actualizada = crud.update_transaccion(db, transaccion_id, transaccion)
    if not trans_actualizada:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    return trans_actualizada

@router.delete("/{transaccion_id}")
def eliminar_transaccion(transaccion_id: int, db: Session = Depends(get_db)):
    trans = crud.delete_transaccion(db, transaccion_id)
    if not trans:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    return {"mensaje": "Transacción eliminada"}