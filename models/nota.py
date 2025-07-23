from sqlalchemy import Column, ForeignKey, Integer, Text
from sqlalchemy.orm import relationship
from database.database import Base


class Nota(Base):
    __tablename__ = "nota"
    __table_args__ = {"sqlite_autoincrement": True}

    id = Column(Integer, primary_key=True, autoincrement=True)
    id_sesion = Column(Integer, ForeignKey("sesion.id", ondelete="CASCADE"), nullable=False)
    detalle = Column(Text, nullable=False)

    sesion = relationship("Sesion", back_populates="notas")