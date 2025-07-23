from database.database import Base
from sqlalchemy import Column, Text, Integer
from sqlalchemy.orm import relationship


class Paciente(Base):
    __tablename__ = "paciente"
    __table_args__ = {"sqlite_autoincrement": True}

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(Text, nullable=False)
    fecha_nacimiento = Column(Text, nullable=False)
    edad = Column(Integer)
    escolaridad = Column(Text)
    unidad_educativa = Column(Text)
    fecha_ingreso = Column(Text)
    motivo_ingreso = Column(Text)

    # Relaciones
    sesiones = relationship("Sesion", back_populates="paciente", cascade="all, delete-orphan")
    antecedentes = relationship("Antecedente", back_populates="paciente", cascade="all, delete-orphan")