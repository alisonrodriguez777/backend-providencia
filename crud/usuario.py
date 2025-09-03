from pydantic import BaseModel

from core.security import pwd_context
from schemas.usuario import UsuarioCreate, UsuarioUpdate
from sqlalchemy.orm import Session
from models.usuario import Usuario
from fastapi import HTTPException, status


def crear_usuario(usuario: UsuarioCreate, db: Session):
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

def actualizar_usuario(usuario_id: int, usuario_data: UsuarioUpdate, db: Session):
    # Obtener el usuario existente
    usuario = db.query(Usuario).filter(Usuario.id == usuario_id).first()
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    if usuario_data.username and usuario_data.username != usuario.username:
        existing_user = db.query(Usuario).filter(
            Usuario.username == usuario_data.username,
            Usuario.id != usuario_id
        ).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="El username ya está en uso por otro usuario"
            )
    if usuario_data.nombre is not None:
        usuario.nombre = usuario_data.nombre
    if usuario_data.username is not None:
        usuario.username = usuario_data.username
    if usuario_data.rol is not None:
        usuario.rol = usuario_data.rol

    if usuario_data.password:
        usuario.set_password(usuario_data.password)

    if usuario_data.codigo:
        usuario.set_codigo(usuario_data.codigo)
    try:
        db.commit()
        db.refresh(usuario)
        return usuario
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al actualizar usuario: {str(e)}"
        )

class LoginRequest(BaseModel):
    username: str
    password: str

class CodigoRequest(BaseModel):
    username: str
    codigo: str

def login(datos: LoginRequest, db: Session):
    usuario = db.query(Usuario).filter(Usuario.username == datos.username).first()
    if not usuario or not pwd_context.verify(datos.password, usuario.password):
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
        "nombre": usuario.nombre,
        "rol": usuario.rol,
        "id": usuario.id
    }

