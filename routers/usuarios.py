from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from crud.usuario import LoginRequest, CodigoRequest
from database.database import get_db
from schemas.usuario import Usuario, UsuarioCreate, UsuarioUpdate
from crud import usuario as crud_usuario
router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)


@router.post("/", response_model=Usuario)
def crear_usuario(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    return crud_usuario.crear_usuario(usuario, db)

@router.get("/", response_model=list[Usuario])
def obtener_usuarios(db: Session = Depends(get_db)):
    return crud_usuario.obtener_usuarios(db)

@router.get("/{usuario_id}", response_model=Usuario)
def obtener_usuario(usuario_id: int, db: Session = Depends(get_db)):
    return crud_usuario.obtener_usuario(usuario_id, db)


@router.put("/{usuario_id}", response_model=Usuario)
def actualizar_usuario(
    usuario_id: int,
    usuario: UsuarioUpdate,
    db: Session = Depends(get_db)
):
    return crud_usuario.actualizar_usuario(usuario_id, usuario, db)

@router.post("/login")
def login(datos: LoginRequest, db: Session = Depends(get_db)):
    return crud_usuario.login(datos, db)

@router.post("/verificar-codigo")
def verificar_codigo(datos: CodigoRequest, db: Session = Depends(get_db)):
    return crud_usuario.verificar_codigo(datos, db)


