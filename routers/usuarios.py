from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from crud.usuario import LoginRequest, CodigoRequest
from database.database import get_db
from schemas.usuario import Usuario, UsuarioCreate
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


@router.post("/login")
def login(datos: LoginRequest, db: Session = Depends(get_db)):
    return crud_usuario.login(datos, db)


@router.post("/verificar-codigo")
def verificar_codigo(datos: CodigoRequest, db: Session = Depends(get_db)):
    return crud_usuario.verificar_codigo(datos, db)





# @router.post("/", response_model=schemas.Usuario)
# def crear_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
#     # Validar si username ya existe, etc.
#     if db.query(models.Usuario).filter(models.Usuario.username == usuario.username).first():
#         raise HTTPException(status_code=400, detail="Username ya existe")
#
#     nuevo_usuario = models.Usuario(
#         username=usuario.username,
#         nombre=usuario.nombre,
#     )
#     nuevo_usuario.set_password(usuario.password)
#     nuevo_usuario.set_codigo(usuario.codigo)
#
#     db.add(nuevo_usuario)
#     db.commit()
#     db.refresh(nuevo_usuario)
#     return nuevo_usuario
#
# # -------------------------------
# # Obtener todos los usuarios
# # -------------------------------
# @router.get("/", response_model=list[schemas.Usuario])
# def obtener_usuarios(db: Session = Depends(get_db)):
#     return db.query(models.Usuario).all()
#
# # -------------------------------
# # Obtener usuario por ID
# # -------------------------------
# @router.get("/{usuario_id}", response_model=schemas.Usuario)
# def obtener_usuario(usuario_id: int, db: Session = Depends(get_db)):
#     usuario = db.query(models.Usuario).filter(models.Usuario.id == usuario_id).first()
#     if not usuario:
#         raise HTTPException(status_code=404, detail="Usuario no encontrado")
#     return usuario
#
#
# # Esquemas auxiliares para login
# class LoginRequest(BaseModel):
#     username: str
#     password: str
#
# class CodigoRequest(BaseModel):
#     username: str
#     codigo: str
#
# # -------------------------------
# # Paso 1: Login con username y password
# # -------------------------------
# @router.post("/login")
# def login(datos: LoginRequest, db: Session = Depends(get_db)):
#     usuario = db.query(models.Usuario).filter(models.Usuario.username == datos.username).first()
#     if not usuario or not pwd_context.verify(datos.password, usuario.hashed_password):
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciales inválidas")
#
#     return {"mensaje": "Contraseña válida. Continúa con la verificación del código PIN."}
#
#
# @router.post("/verificar-codigo")
# def verificar_codigo(datos: CodigoRequest, db: Session = Depends(get_db)):
#     usuario = db.query(models.Usuario).filter(models.Usuario.username == datos.username).first()
#     if not usuario:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Usuario no encontrado")
#
#     codigo_real = usuario.get_codigo()  # Aquí desencripta el código
#     if datos.codigo != codigo_real:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Código PIN incorrecto")
#
#     return {"mensaje": "Inicio de sesión exitoso"}







