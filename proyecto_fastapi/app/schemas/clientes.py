from pydantic import BaseModel
from typing import Optional


class RegistroCliente(BaseModel):
    nombre: str
    edad: int
    descripcion: Optional[str] = None


class Cliente(RegistroCliente):
    id: int