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



