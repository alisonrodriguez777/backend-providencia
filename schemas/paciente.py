from pydantic import BaseModel
from datetime import date
from typing import List, Optional
from schemas.antecedente import Antecedente

class PacienteBase(BaseModel):
    nombre: str
    fecha_nacimiento: date
    edad: int
    escolaridad: str
    unidad_educativa: str
    fecha_ingreso: date
    motivo_ingreso: str
    activo: bool = True

class PacienteCreate(PacienteBase):
    pass

class PacienteUpdate(BaseModel):
    nombre: Optional[str]
    fecha_nacimiento: Optional[date]
    edad: Optional[int]
    escolaridad: Optional[str]
    unidad_educativa: Optional[str]
    fecha_ingreso: Optional[date]
    motivo_ingreso: Optional[str]
    activo: Optional[bool]

class Paciente(PacienteBase):
    id: int
    antecedentes: List[Antecedente] = []

    class Config:
        from_attributes = True