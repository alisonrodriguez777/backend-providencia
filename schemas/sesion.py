from pydantic import BaseModel
from typing import List, Optional
from datetime import  date
from schemas.nota import Nota
from schemas.paciente import Paciente

class SesionBase(BaseModel):
    id_paciente: int
    fecha: date
    detalle: str

class SesionCreate(SesionBase):
    pass

class Sesion(SesionBase):
    id: int
    notas: List[Nota] = []
    paciente: Optional[Paciente]
    diagnostico: Optional[str] = None

    class Config:
        from_attributes = True