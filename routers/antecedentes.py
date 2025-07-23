# routes/antecedente.py
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Response, Form
from sqlalchemy.orm import Session
from typing import List
import os
from crud import antecedente as crud_antecedente
from database.database import SessionLocal, get_db
from models import models
from schemas.antecedente import Antecedente

router = APIRouter(
    prefix="/antecedentes",
    tags=["Antecedentes"]
)


# Obtener todos los antecedentes
@router.get("/", response_model=List[Antecedente])
def obtener_antecedentes(db: Session = Depends(get_db)):
    return crud_antecedente.obtener_antecedentes(db)

@router.get("/paciente/{paciente_id}", response_model=List[Antecedente])
def obtener_antecedentes_por_paciente(paciente_id: int, db: Session = Depends(get_db)):
    return crud_antecedente.obtener_antecedentes_por_paciente(db, paciente_id)

@router.get("/{antecedente_id}/descargar")
def descargar_antecedente(antecedente_id: int, db: Session = Depends(get_db)):
    return crud_antecedente.descargar_antecedente(db, antecedente_id)

@router.post("/", response_model=Antecedente)
async def crear_antecedente(id_paciente: int = Form() ,archivo: UploadFile = File(...), db: Session = Depends(get_db)):
    return await crud_antecedente.subir_antecedente(db, id_paciente,archivo)

@router.delete("/{antecedente_id}", status_code=204)
def eliminar_antecedente(antecedente_id: int, db: Session = Depends(get_db)):
    return crud_antecedente.eliminar_antecedente(db, antecedente_id)


