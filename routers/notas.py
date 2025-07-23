# routes/notas.py (o como lo nombres tú)
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from crud import nota as crud_nota
from database.database import  get_db
from schemas.nota import NotaCreate, Nota
router = APIRouter(
    prefix="/notas",
    tags=["Notas"]
)


# Obtener todas las notas
@router.get("/", response_model=List[Nota])
def obtener_notas(db: Session = Depends(get_db)):
    return crud_nota.obtener_notas(db)


@router.get("/sesion/{sesion_id}", response_model=List[Nota])
def obtener_notas_por_sesion(sesion_id: int, db: Session = Depends(get_db)):
    return crud_nota.obtener_notas_por_sesion(db, sesion_id)

@router.post("/", response_model=Nota)
def crear_nota(nota: NotaCreate, db: Session = Depends(get_db)):
    return crud_nota.crear_nota(db, nota)

@router.delete("/{nota_id}", status_code=204)
def eliminar_nota(nota_id: int, db: Session = Depends(get_db)):
    return crud_nota.eliminar_nota(db, nota_id)



# @router.get("/", response_model=List[schemas.Nota])
# def obtener_notas(db: Session = Depends(get_db)):
#     return db.query(models.Nota).all()
#
# # Obtener notas por sesión
# @router.get("/sesion/{sesion_id}", response_model=List[schemas.Nota])
# def obtener_notas_por_sesion(sesion_id: int, db: Session = Depends(get_db)):
#     notas = db.query(models.Nota).filter(models.Nota.id_sesion == sesion_id).all()
#     if not notas:
#         raise HTTPException(status_code=404, detail="No se encontraron notas para esta sesión")
#     return notas
#
# # Crear una nueva nota
# @router.post("/", response_model=schemas.Nota)
# def crear_nota(nota: schemas.NotaCreate, db: Session = Depends(get_db)):
#     # Verificar que la sesión existe
#     sesion = db.query(models.Sesion).filter(models.Sesion.id == nota.id_sesion).first()
#     if not sesion:
#         raise HTTPException(status_code=404, detail="Sesión no encontrada")
#
#     nueva_nota = models.Nota(**nota.dict())
#     db.add(nueva_nota)
#     db.commit()
#     db.refresh(nueva_nota)
#     return nueva_nota
#
# # Eliminar una nota por ID
# @router.delete("/{nota_id}", status_code=204)
# def eliminar_nota(nota_id: int, db: Session = Depends(get_db)):
#     nota = db.query(models.Nota).filter(models.Nota.id == nota_id).first()
#     if not nota:
#         raise HTTPException(status_code=404, detail="Nota no encontrada")
#     db.delete(nota)
#     db.commit()
#     return
