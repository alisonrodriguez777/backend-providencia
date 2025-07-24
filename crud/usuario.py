from pydantic import BaseModel

from core.security import pwd_context
from schemas.usuario import UsuarioCreate
from sqlalchemy.orm import Session
from models.usuario import Usuario
from fastapi import HTTPException, status


def crear_usuario(usuario: UsuarioCreate, db: Session):
    # Validar si username ya existe, etc.
    if db.query(Usuario).filter(Usuario.username == usuario.username).first():
        raise HTTPException(status_code=400, detail="Username ya existe")

    nuevo_usuario = Usuario(
        username=usuario.username,
        nombre=usuario.nombre,
    )
    nuevo_usuario.set_password(usuario.password)
    nuevo_usuario.set_codigo(usuario.codigo)

    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    return nuevo_usuario

# -------------------------------
# Obtener todos los usuarios
# -------------------------------

def obtener_usuarios(db: Session):
    return db.query(Usuario).all()

# -------------------------------
# Obtener usuario por ID
# -------------------------------

def obtener_usuario(usuario_id: int, db: Session ):
    usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario


# Esquemas auxiliares para login
class LoginRequest(BaseModel):
    username: str
    password: str

class CodigoRequest(BaseModel):
    username: str
    codigo: str

# -------------------------------
# Paso 1: Login con username y password
# -------------------------------

def login(datos: LoginRequest, db: Session):
    usuario = db.query(Usuario).filter(Usuario.username == datos.username).first()
    if not usuario or not pwd_context.verify(datos.password, usuario.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales inválidas")

    return {"mensaje": "Contraseña válida. Continúa con la verificación del código PIN."}



def verificar_codigo(datos: CodigoRequest, db: Session):
    usuario = db.query(Usuario).filter(Usuario.username == datos.username).first()
    if not usuario:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Usuario no encontrado")

    codigo_real = usuario.get_codigo()
    if datos.codigo != codigo_real:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Código PIN incorrecto")

    return {
        "mensaje": "Inicio de sesión exitoso",
        "username": usuario.username,
        "rol": usuario.rol,
        "id": usuario.id
    }

