from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from sqlalchemy import func
from crud import paciente as crud_paciente
from crud.paciente import archivar_paciente
from database.database import SessionLocal
from models import models
from schemas.paciente import Paciente, PacienteCreate, PacienteUpdate
from database.database import get_db
router = APIRouter(
    prefix="/pacientes",
    tags=["Pacientes"]
)

#CREAR PACIENTES
@router.post("/", response_model=Paciente)
def crear_paciente(paciente: PacienteCreate, db: Session = Depends(get_db)):
    return crud_paciente.crear_paciente(db, paciente)


#OBTENER PACIENTES
@router.get("/", response_model=list[Paciente])
def obtener_pacientes(db: Session = Depends(get_db)):
    return crud_paciente.obtener_pacientes(db)

@router.get("/archivados", response_model=List[Paciente])
def get_pacientes_archivados(db: Session = Depends(get_db)):
    return crud_paciente.obtener_pacientes_archivados(db)


@router.get("/{paciente_id}", response_model=Paciente)
def obtener_paciente(paciente_id: int, db: Session = Depends(get_db)):
    return crud_paciente.obtener_paciente_id(db, paciente_id)


@router.get("/buscar/", response_model=List[Paciente])
def buscar_pacientes(nombre: str , db: Session = Depends(get_db)):
    return crud_paciente.buscar_paciente(db, nombre)

@router.put("/{paciente_id}", response_model=Paciente)
def editar(paciente_id: int, paciente_actualizado: PacienteUpdate, db: Session = Depends(get_db)):
    return crud_paciente.editar_paciente(db, paciente_id, paciente_actualizado)


@router.delete("/{paciente_id}", response_model=Paciente)
def eliminar_paciente(paciente_id: int, db: Session = Depends(get_db)):
    return crud_paciente.eliminar_paciente(db, paciente_id)

@router.patch("/{id}/archivar", response_model=Paciente)
def patch_archivar_paciente(id: int, db: Session = Depends(get_db)):
    return archivar_paciente(db, id)


@router.get("/archivados", response_model=List[Paciente])
def get_pacientes_archivados(db: Session = Depends(get_db)):
    return crud_paciente.obtener_pacientes_archivados(db)

@router.patch("/{id}/desarchivar", response_model=Paciente)
def patch_desarchivar_paciente(id: int, db: Session = Depends(get_db)):
    return crud_paciente.desarchivar_paciente(db, id)