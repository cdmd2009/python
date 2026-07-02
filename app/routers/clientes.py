from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from .. import crud, models
from ..database import get_session

router = APIRouter(prefix="/clientes", tags=["Clientes"])

@router.post("/", response_model=models.ClienteRead)
def crear_cliente(cliente: models.ClienteCreate, session: Session = Depends(get_session)):
    return crud.create_cliente(session, cliente)

@router.get("/", response_model=list[models.ClienteRead])
def listar_clientes(skip: int = 0, limit: int = 100, session: Session = Depends(get_session)):
    return crud.get_clientes(session, skip=skip, limit=limit)

@router.get("/{cliente_id}", response_model=models.ClienteRead)
def obtener_cliente(cliente_id: int, session: Session = Depends(get_session)):
    cliente = crud.get_cliente(session, cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente

@router.put("/{cliente_id}", response_model=models.ClienteRead)
def actualizar_cliente(cliente_id: int, cliente: models.ClienteCreate, session: Session = Depends(get_session)):
    cliente_actualizado = crud.update_cliente(session, cliente_id, cliente)
    if not cliente_actualizado:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return cliente_actualizado

@router.delete("/{cliente_id}")
def eliminar_cliente(cliente_id: int, session: Session = Depends(get_session)):
    cliente = crud.delete_cliente(session, cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente no encontrado")
    return {"mensaje": "Cliente eliminado"}