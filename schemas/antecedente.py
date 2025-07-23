from pydantic import BaseModel

class AntecedenteBase(BaseModel):
    id_paciente: int
    nombre: str
    tipo_mime: str

class AntecedenteCreate(AntecedenteBase):
    datos: str  # Base64 encoded string

class Antecedente(AntecedenteBase):
    id: int

    class Config:
        from_attributes = True