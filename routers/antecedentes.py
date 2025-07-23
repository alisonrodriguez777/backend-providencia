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



# # Obtener antecedentes por paciente
# @router.get("/paciente/{paciente_id}", response_model=List[schemas.Antecedente])
# def obtener_antecedentes_por_paciente(paciente_id: int, db: Session = Depends(get_db)):
#     antecedentes = db.query(models.Antecedente).filter(models.Antecedente.id_paciente == paciente_id).all()
#     if not antecedentes:
#         raise HTTPException(status_code=404, detail="No se encontraron antecedentes para este paciente")
#     return antecedentes
#
#
# # Descargar un antecedente específico
# @router.get("/{antecedente_id}/descargar")
# def descargar_antecedente(antecedente_id: int, db: Session = Depends(get_db)):
#     antecedente = db.query(models.Antecedente).filter(models.Antecedente.id == antecedente_id).first()
#     if not antecedente:
#         raise HTTPException(status_code=404, detail="Antecedente no encontrado")
#
#     return Response(
#         content=antecedente.datos,
#         media_type=antecedente.tipo_mime,
#         headers={
#             "Content-Disposition": f"attachment; filename={antecedente.nombre}"
#         }
#     )
#
#
# # Subir un nuevo antecedente
# @router.post("/", response_model=schemas.Antecedente)
# async def crear_antecedente(
#         paciente_id: int,
#         archivo: UploadFile = File(...),
#         db: Session = Depends(get_db)
# ):
#     # Verificar que el paciente existe
#     paciente = db.query(models.Paciente).filter(models.Paciente.id == paciente_id).first()
#     if not paciente:
#         raise HTTPException(status_code=404, detail="Paciente no encontrado")
#
#     # Leer el archivo
#     datos = await archivo.read()
#
#     nuevo_antecedente = models.Antecedente(
#         id_paciente=paciente_id,
#         nombre=archivo.filename,
#         tipo_mime=archivo.content_type,
#         datos=datos
#     )
#
#     db.add(nuevo_antecedente)
#     db.commit()
#     db.refresh(nuevo_antecedente)
#     return nuevo_antecedente
#
#
# # Eliminar un antecedente
# @router.delete("/{antecedente_id}", status_code=204)
# def eliminar_antecedente(antecedente_id: int, db: Session = Depends(get_db)):
#     antecedente = db.query(models.Antecedente).filter(models.Antecedente.id == antecedente_id).first()
#     if not antecedente:
#         raise HTTPException(status_code=404, detail="Antecedente no encontrado")
#     db.delete(antecedente)
#     db.commit()
#     return