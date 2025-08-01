from typing import Optional
from pydantic import BaseModel, validator, field_validator


class UsuarioBase(BaseModel):
    nombre: str
    username: str
    rol: Optional[str] = "usuario"

class UsuarioCreate(UsuarioBase):
    password: str
    codigo: str

class UsuarioUpdate(BaseModel):
    nombre: Optional[str] = None
    username: Optional[str] = None
    password: Optional[str] = None
    confirm_password: Optional[str] = None
    codigo: Optional[str] = None
    confirm_codigo: Optional[str] = None
    rol: Optional[str] = None

    @field_validator('username')
    def username_not_empty(cls, v):
        if v is not None and not v.strip():
            raise ValueError('Username no puede estar vacío')
        return v

    @field_validator('password')
    def password_length(cls, v):
        if v is not None and len(v) < 6:
            raise ValueError('La contraseña debe tener al menos 6 caracteres')
        return v

    @field_validator('confirm_password')
    def passwords_match(cls, v, values):
        if 'password' in values and v != values['password']:
            raise ValueError('Las contraseñas no coinciden')
        return v

    @field_validator('confirm_codigo')
    def codigos_match(cls, v, values):
        if 'codigo' in values and v != values['codigo']:
            raise ValueError('Los códigos no coinciden')
        return v

class Usuario(UsuarioBase):
    id: int

    class Config:
        from_attributes = True