from pydantic import BaseModel

class NotaBase(BaseModel):
    id_sesion: int
    detalle: str

class NotaCreate(NotaBase):
    pass

class Nota(NotaBase):
    id: int

    class Config:
        from_attributes = True