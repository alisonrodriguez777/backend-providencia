from sqlalchemy import Column, ForeignKey, String, LargeBinary, Integer
from sqlalchemy.orm import relationship
from database.database import Base



class Antecedente(Base):
    __tablename__ = "antecedentes"
    __table_args__ = {"sqlite_autoincrement": True}

    id = Column(Integer, primary_key=True, autoincrement=True)
    id_paciente = Column(Integer, ForeignKey("paciente.id", ondelete="CASCADE"), nullable=False)
    nombre = Column(String(255))  # Nombre original del archivo
    tipo_mime = Column(String(100))  # Tipo MIME (ej: 'application/pdf')
    datos = Column(LargeBinary)  # Datos binarios del archivo

    paciente = relationship("Paciente", back_populates="antecedentes")
