# app/routers/transacciones.py
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from .. import crud, models
from ..database import get_session

router = APIRouter(prefix="/transacciones", tags=["Transacciones"])

@router.post("/{factura_id}", response_model=models.TransaccionRead)
def crear_transaccion(
    factura_id: int,
    transaccion: models.TransaccionCreate,
    session: Session = Depends(get_session)
):
    return crud.create_transaccion(session, transaccion, factura_id)

@router.get("/", response_model=list[models.TransaccionRead])
def listar_transacciones(skip: int = 0, limit: int = 100, session: Session = Depends(get_session)):
    return crud.get_transacciones(session, skip=skip, limit=limit)

@router.get("/{transaccion_id}", response_model=models.TransaccionRead)
def obtener_transaccion(transaccion_id: int, session: Session = Depends(get_session)):
    trans = crud.get_transaccion(session, transaccion_id)
    if not trans:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    return trans

@router.put("/{transaccion_id}", response_model=models.TransaccionRead)
def actualizar_transaccion(
    transaccion_id: int,
    transaccion: models.TransaccionCreate,
    session: Session = Depends(get_session)
):
    trans_actualizada = crud.update_transaccion(session, transaccion_id, transaccion)
    if not trans_actualizada:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    return trans_actualizada

@router.delete("/{transaccion_id}")
def eliminar_transaccion(transaccion_id: int, session: Session = Depends(get_session)):
    trans = crud.delete_transaccion(session, transaccion_id)
    if not trans:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    return {"mensaje": "Transacción eliminada"}