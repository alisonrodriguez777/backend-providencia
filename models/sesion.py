from database.database import Base
from sqlalchemy import Column, ForeignKey, Text, Integer
from sqlalchemy.orm import relationship

class Sesion(Base):
    __tablename__ = "sesion"
    __table_args__ = {"sqlite_autoincrement": True}

    id = Column(Integer, primary_key=True, autoincrement=True)
    id_paciente = Column(Integer, ForeignKey("paciente.id", ondelete="CASCADE"), nullable=False)
    fecha = Column(Text, nullable=False)
    detalle = Column(Text)
    diagnostico = Column(Text)

    # Relaciones
    paciente = relationship("Paciente", back_populates="sesiones")
    notas = relationship("Nota", back_populates="sesion", cascade="all, delete-orphan")