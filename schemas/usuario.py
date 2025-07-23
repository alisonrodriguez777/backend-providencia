from pydantic import BaseModel


class UsuarioBase(BaseModel):
    nombre: str
    username: str

class UsuarioCreate(UsuarioBase):
    password: str
    codigo: str

class Usuario(UsuarioBase):
    id: int

    class Config:
        from_attributes = True




