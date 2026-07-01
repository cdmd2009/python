from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, schemas
from ..database import SessionLocal

router = APIRouter(prefix="/facturas", tags=["Facturas"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.Factura)
def crear_factura(factura: schemas.FacturaCreate, db: Session = Depends(get_db)):
    return crud.create_factura(db, factura)

@router.get("/", response_model=list[schemas.Factura])
def listar_facturas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_facturas(db, skip=skip, limit=limit)

@router.get("/{factura_id}", response_model=schemas.Factura)
def obtener_factura(factura_id: int, db: Session = Depends(get_db)):
    factura = crud.get_factura(db, factura_id)
    if not factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")
    return factura

@router.put("/{factura_id}", response_model=schemas.Factura)
def actualizar_factura(factura_id: int, factura: schemas.FacturaCreate, db: Session = Depends(get_db)):
    factura_actualizada = crud.update_factura(db, factura_id, factura)
    if not factura_actualizada:
        raise HTTPException(status_code=404, detail="Factura no encontrada")
    return factura_actualizada

@router.delete("/{factura_id}")
def eliminar_factura(factura_id: int, db: Session = Depends(get_db)):
    factura = crud.delete_factura(db, factura_id)
    if not factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")
    return {"mensaje": "Factura eliminada"}