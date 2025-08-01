from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.nota import Nota
from models.sesion import Sesion
from schemas.nota import NotaCreate


def obtener_notas(db: Session):
    return db.query(Nota).all()

def obtener_notas_por_sesion(db: Session, sesion_id: int):
    notas = db.query(Nota).filter(Nota.id_sesion == sesion_id).all()
    if not notas:
        raise HTTPException(status_code=404, detail="no se encontraron notas para esta sesion")
    return notas

def crear_nota(db: Session, nota_data: NotaCreate):
    sesion = db.query(Sesion).filter(Sesion.id == nota_data.id_sesion).first()
    if not sesion:
        raise HTTPException(status_code=404, detail="no se encontro la sesion")
    nueva_nota = Nota(**nota_data.model_dump())
    db.add(nueva_nota)
    db.commit()
    db.refresh(nueva_nota)
    return nueva_nota

def eliminar_nota(db: Session, nota_id: int):
    nota: db.get(Nota, nota_id)
    if not nota:
        raise HTTPException(status_code=404, detail="nota no encontrada")
    db.delete(nota)
    db.commit()
    return