from sqlalchemy.orm import Session
from fastapi import HTTPException, Response, UploadFile, File

import crud.paciente
from models.antecedente import Antecedente
from models.paciente import Paciente


def obtener_antecedentes(db:Session):
    return db.query(Antecedente)

def obtener_antecedentes_por_paciente(db: Session, paciente_id: int):
    crud.paciente.obtener_paciente_id(db, paciente_id)
    antecedentes = db.query(Antecedente).filter(Antecedente.id_paciente == paciente_id).all()
    return antecedentes

def descargar_antecedente(db: Session, id_antecedente: int):
    antecedente = db.query(Antecedente).filter(Antecedente.id == id_antecedente).first()
    if not antecedente:
        raise HTTPException(status_code=404, detail="Antecedente no encontrado")
    return Response(
        content=antecedente.datos,
        media_type=antecedente.tipo_mime,
        headers={
            "Content-Disposition": f"attachment; filename={antecedente.nombre}"

        }
    )

async def subir_antecedente(db:Session, id_paciente: int, archivo: UploadFile = File(...)):
    paciente = db.get(Paciente, id_paciente)
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")
    datos = await archivo.read()
    nuevo_antecedente = Antecedente(
        id_paciente = id_paciente,
        nombre = archivo.filename,
        tipo_mime = archivo.content_type,
        datos = datos
    )
    db.add(nuevo_antecedente)
    db.commit()
    db.refresh(nuevo_antecedente)
    return nuevo_antecedente

def eliminar_antecedente(db: Session, antencedente_id: int):
    antecedente = db.get(Antecedente, antencedente_id)
    if not antecedente:
        raise HTTPException(status_code=404, detail="Antecedente no encontrado")
    db.delete(antecedente)
    db.commit()
    return