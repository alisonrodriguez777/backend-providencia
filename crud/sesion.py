from models.sesion import Sesion
from models.paciente import Paciente
from schemas.sesion import SesionCreate
from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException





def obtener_sesiones(db: Session):
    return (
        db.query(Sesion)
        .options(
            joinedload(Sesion.paciente).joinedload(Paciente.antecedentes),
            joinedload(Sesion.notas)
        )
        .all()
    )

def crear_sesion(sesion: SesionCreate, db: Session):
    # Verificar que el paciente existe
    paciente = db.query(Paciente).filter(Paciente.id == sesion.id_paciente).first()
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")

    # Crear la sesión
    nueva_sesion = Sesion(**sesion.dict())
    db.add(nueva_sesion)
    db.commit()
    db.refresh(nueva_sesion)
    return nueva_sesion



def obtener_sesiones_por_paciente(paciente_id: int, db: Session):
    return db.query(Sesion).options(
        joinedload(Sesion.paciente).joinedload(Paciente.antecedentes),
        joinedload(Sesion.notas)
    ).filter(Sesion.id_paciente == paciente_id).all()



def actualizar_sesion(
        sesion_id: int,
        sesion_actualizada: SesionCreate,
        db: Session
):
    # Buscar la sesión existente
    sesion_db = db.query(Sesion).filter(Sesion.id == sesion_id).first()
    if not sesion_db:
        raise HTTPException(status_code=404, detail="Sesión no encontrada")

    # Verificar que el paciente existe si se está actualizando
    if sesion_actualizada.id_paciente != sesion_db.id_paciente:
        paciente = db.query(Paciente).filter(Paciente.id == sesion_actualizada.id_paciente).first()
        if not paciente:
            raise HTTPException(status_code=404, detail="Paciente no encontrado")

    # Actualizar cada campo
    for field, value in sesion_actualizada.dict().items():
        setattr(sesion_db, field, value)

    db.commit()
    db.refresh(sesion_db)
    return sesion_db



def eliminar_sesion(sesion_id: int, db: Session ):
    sesion = db.query(Sesion).options(
        joinedload(Sesion.paciente).joinedload(Paciente.antecedentes),
        joinedload(Sesion.notas)
    ).filter(Sesion.id == sesion_id).first()

    if not sesion:
        raise HTTPException(status_code=404, detail="Sesión no encontrada")

    sesion_data = sesion  # mantenemos copia cargada

    db.delete(sesion)
    db.commit()

    return sesion_data