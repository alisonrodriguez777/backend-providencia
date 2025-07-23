from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from typing import List

from database.database import SessionLocal, get_db
from models import models
from schemas import schemas
from crud import sesion as crud_sesion
from schemas.sesion import SesionCreate, Sesion
router = APIRouter(
    prefix="/sesiones",
    tags=["Sesiones"]
)

@router.get("/", response_model=List[Sesion])
def obtener_sesiones(db: Session = Depends(get_db)):
    return crud_sesion.obtener_sesiones(db)

@router.post("/", response_model=Sesion)
def crear_sesion(sesion: SesionCreate, db: Session = Depends(get_db)):
    return crud_sesion.crear_sesion(sesion, db)


@router.get("/{paciente_id}", response_model=List[Sesion])
def obtener_sesiones_por_paciente(paciente_id: int, db: Session = Depends(get_db)):
    return crud_sesion.obtener_sesiones_por_paciente(paciente_id, db)

@router.put("/{sesion_id}", response_model=Sesion)
def actualizar_sesion(
        sesion_id: int,
        sesion_actualizada: SesionCreate,
        db: Session = Depends(get_db)
):
    return crud_sesion.actualizar_sesion(sesion_id, sesion_actualizada, db)

@router.delete("/{sesion_id}", response_model=Sesion)
def eliminar_sesion(sesion_id: int, db: Session = Depends(get_db)):
    return crud_sesion.eliminar_sesion(sesion_id, db)




# @router.get("/", response_model=List[schemas.Sesion])
# def obtener_sesiones(db: Session = Depends(get_db)):
#     return (
#         db.query(models.Sesion)
#         .options(
#             joinedload(models.Sesion.paciente).joinedload(models.Paciente.antecedentes),
#             joinedload(models.Sesion.notas)
#         )
#         .all()
#     )
# @router.post("/", response_model=schemas.Sesion)
# def crear_sesion(sesion: schemas.SesionCreate, db: Session = Depends(get_db)):
#     # Verificar que el paciente existe
#     paciente = db.query(models.Paciente).filter(models.Paciente.id == sesion.id_paciente).first()
#     if not paciente:
#         raise HTTPException(status_code=404, detail="Paciente no encontrado")
#
#     # Crear la sesión
#     nueva_sesion = models.Sesion(**sesion.dict())
#     db.add(nueva_sesion)
#     db.commit()
#     db.refresh(nueva_sesion)
#     return nueva_sesion
#
#
# @router.get("/{paciente_id}", response_model=List[schemas.Sesion])
# def obtener_sesiones_por_paciente(paciente_id: int, db: Session = Depends(get_db)):
#     return db.query(models.Sesion).options(
#         joinedload(models.Sesion.paciente).joinedload(models.Paciente.antecedentes),
#         joinedload(models.Sesion.notas)
#     ).filter(models.Sesion.id_paciente == paciente_id).all()
#
#
# @router.put("/{sesion_id}", response_model=schemas.Sesion)
# def actualizar_sesion(
#         sesion_id: int,
#         sesion_actualizada: schemas.SesionCreate,
#         db: Session = Depends(get_db)
# ):
#     # Buscar la sesión existente
#     sesion_db = db.query(models.Sesion).filter(models.Sesion.id == sesion_id).first()
#     if not sesion_db:
#         raise HTTPException(status_code=404, detail="Sesión no encontrada")
#
#     # Verificar que el paciente existe si se está actualizando
#     if sesion_actualizada.id_paciente != sesion_db.id_paciente:
#         paciente = db.query(models.Paciente).filter(models.Paciente.id == sesion_actualizada.id_paciente).first()
#         if not paciente:
#             raise HTTPException(status_code=404, detail="Paciente no encontrado")
#
#     # Actualizar cada campo
#     for field, value in sesion_actualizada.dict().items():
#         setattr(sesion_db, field, value)
#
#     db.commit()
#     db.refresh(sesion_db)
#     return sesion_db
#
#
# @router.delete("/{sesion_id}", response_model=schemas.Sesion)
# def eliminar_sesion(sesion_id: int, db: Session = Depends(get_db)):
#     sesion = db.query(models.Sesion).options(
#         joinedload(models.Sesion.paciente).joinedload(models.Paciente.antecedentes),
#         joinedload(models.Sesion.notas)
#     ).filter(models.Sesion.id == sesion_id).first()
#
#     if not sesion:
#         raise HTTPException(status_code=404, detail="Sesión no encontrada")
#
#     sesion_data = sesion  # mantenemos copia cargada
#
#     db.delete(sesion)
#     db.commit()
#
#     return sesion_data