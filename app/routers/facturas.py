# app/routers/facturas.py
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from .. import crud, models
from ..database import get_session

router = APIRouter(prefix="/facturas", tags=["Facturas"])

@router.post("/", response_model=models.FacturaRead)
def crear_factura(factura: models.FacturaCreate, session: Session = Depends(get_session)):
    return crud.create_factura(session, factura)

@router.get("/", response_model=list[models.FacturaRead])
def listar_facturas(skip: int = 0, limit: int = 100, session: Session = Depends(get_session)):
    return crud.get_facturas(session, skip=skip, limit=limit)

@router.get("/{factura_id}", response_model=models.FacturaRead)
def obtener_factura(factura_id: int, session: Session = Depends(get_session)):
    factura = crud.get_factura(session, factura_id)
    if not factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")
    return factura

@router.put("/{factura_id}", response_model=models.FacturaRead)
def actualizar_factura(factura_id: int, factura: models.FacturaCreate, session: Session = Depends(get_session)):
    factura_actualizada = crud.update_factura(session, factura_id, factura)
    if not factura_actualizada:
        raise HTTPException(status_code=404, detail="Factura no encontrada")
    return factura_actualizada

@router.delete("/{factura_id}")
def eliminar_factura(factura_id: int, session: Session = Depends(get_session)):
    factura = crud.delete_factura(session, factura_id)
    if not factura:
        raise HTTPException(status_code=404, detail="Factura no encontrada")
    return {"mensaje": "Factura eliminada"}