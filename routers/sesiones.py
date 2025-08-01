from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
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

