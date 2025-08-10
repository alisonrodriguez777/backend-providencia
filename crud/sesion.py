from IA.diagnostico import generar_diagnostico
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
    sesion_db = db.query(Sesion).filter(Sesion.id == sesion_id).first()
    if not sesion_db:
        raise HTTPException(status_code=404, detail="Sesión no encontrada")
    if sesion_actualizada.id_paciente != sesion_db.id_paciente:
        paciente = db.query(Paciente).filter(Paciente.id == sesion_actualizada.id_paciente).first()
        if not paciente:
            raise HTTPException(status_code=404, detail="Paciente no encontrado")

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
    sesion_data = sesion
    db.delete(sesion)
    db.commit()
    return sesion_data


def crear_sesion(sesion: SesionCreate, db: Session):
    MINIMO_PALABRAS = 20

    def contar_palabras(texto: str) -> int:
        return len(texto.strip().split())

    # Verificar que existe el paciente
    paciente = db.query(Paciente).filter(Paciente.id == sesion.id_paciente).first()
    if not paciente:
        raise HTTPException(status_code=404, detail="Paciente no encontrado")

    # Validar longitud mínima del texto
    detalle_limpio = sesion.detalle.strip()
    if contar_palabras(detalle_limpio) < MINIMO_PALABRAS:
        raise HTTPException(
            status_code=400,
            detail=f"El detalle debe contener al menos {MINIMO_PALABRAS} palabras para generar un diagnóstico válido."
        )

    try:
        # Intentar generar diagnóstico
        diagnostico = generar_diagnostico(detalle_limpio)

        # Validar si hay errores del sistema
        if diagnostico.startswith("ERROR:"):
            raise HTTPException(
                status_code=500,
                detail=f"Error en el sistema de diagnóstico: {diagnostico}"
            )

        # Validar si el modelo respondió que la sesión no es válida
        if (diagnostico == "SESION_INVALIDA" or
                "Sesión inválida" in diagnostico or
                "No se ha detectado una sesión terapéutica válida" in diagnostico):
            raise HTTPException(
                status_code=400,
                detail="El texto proporcionado no parece ser una sesión terapéutica válida. No se generó diagnóstico."
            )

    except HTTPException:
        # Re-lanzar HTTPExceptions (errores de validación)
        raise

    except Exception as e:
        # Cualquier error del sistema - no guardar nada
        raise HTTPException(
            status_code=500,
            detail=f"Error en el sistema de diagnóstico: {str(e)}"
        )

    # Si llegamos aquí, el diagnóstico se generó correctamente
    # Proceder a guardar en base de datos
    try:
        nueva_sesion = Sesion(
            id_paciente=sesion.id_paciente,
            fecha=sesion.fecha,
            detalle=detalle_limpio,
            diagnostico=diagnostico
        )
        db.add(nueva_sesion)
        db.commit()
        db.refresh(nueva_sesion)

        return nueva_sesion

    except Exception as e:
        # Error al guardar en base de datos
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Error al guardar la sesión en la base de datos: {str(e)}"
        )