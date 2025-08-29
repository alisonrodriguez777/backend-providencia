from sqlalchemy import func
from sqlalchemy.orm import Session
from schemas.paciente import PacienteCreate, PacienteUpdate
from models.paciente import Paciente
from fastapi import HTTPException, Query

def crear_paciente(db:Session, paciente_data: PacienteCreate):
    new_paciente = Paciente(**paciente_data.model_dump())
    db.add(new_paciente)
    db.commit()
    db.refresh(new_paciente)
    return new_paciente

def obtener_pacientes(db: Session):
    return db.query(Paciente).filter(Paciente.activo == True).all()

def obtener_paciente_id(db: Session, id: int):
    paciente = db.get(Paciente, id)
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    return paciente

def buscar_paciente(db: Session, nombre: str = Query(..., min_length=1)):
    return (
        db.query(Paciente)
        .filter(
            func.lower(Paciente.nombre).contains(func.lower(nombre)),
            Paciente.activo == True
        )
        .all()
    )


def editar_paciente(db: Session, id: int, paciente: PacienteUpdate):
    paciente_bd = obtener_paciente_id(db, id)
    for field, value in paciente.model_dump().items():
        setattr(paciente_bd, field, value)
    db.commit()
    db.refresh(paciente_bd)
    return paciente_bd

def eliminar_paciente(db: Session, id: int):
    paciente_bd = obtener_paciente_id(db, id)
    db.delete(paciente_bd)
    db.commit()
    return paciente_bd

def archivar_paciente(db: Session, id: int):
    paciente_bd = db.get(Paciente, id)
    if not paciente_bd:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")

    paciente_bd.activo = False
    db.commit()
    db.refresh(paciente_bd)
    return paciente_bd

def obtener_pacientes_archivados(db: Session):
    return db.query(Paciente).filter(Paciente.activo == False).all()


def desarchivar_paciente(db: Session, id: int):
    paciente_bd = db.get(Paciente, id)
    if not paciente_bd:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")

    paciente_bd.activo = True
    db.commit()
    db.refresh(paciente_bd)
    return paciente_bd







