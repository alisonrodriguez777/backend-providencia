# # app/models.py
# from sqlalchemy import Column, Integer, String, Text, ForeignKey, LargeBinary
# from sqlalchemy.orm import relationship
# from database.database import Base
#
#
# from passlib.context import CryptContext
# from cryptography.fernet import Fernet
# import os
# #contraseñas y codigos
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
#
# DEFAULT_FERNET_KEY = "untmgBClEfPe0H-PjzXKlHGDd5656Ik2J1Tk5ZPQ9zo="
# FERNET_KEY = os.environ.get("FERNET_KEY", DEFAULT_FERNET_KEY)
#
#
# if isinstance(FERNET_KEY, str):
#     FERNET_KEY = FERNET_KEY.encode()
#
# fernet = Fernet(FERNET_KEY)
#
# class Paciente(Base):
#     __tablename__ = "paciente"
#     __table_args__ = {"sqlite_autoincrement": True}
#
#     id = Column(Integer, primary_key=True, autoincrement=True)
#     nombre = Column(Text, nullable=False)
#     fecha_nacimiento = Column(Text, nullable=False)
#     edad = Column(Integer)
#     escolaridad = Column(Text)
#     unidad_educativa = Column(Text)
#     fecha_ingreso = Column(Text)
#     motivo_ingreso = Column(Text)
#
#     # Relaciones
#     sesiones = relationship("Sesion", back_populates="paciente", cascade="all, delete-orphan")
#     antecedentes = relationship("Antecedente", back_populates="paciente", cascade="all, delete-orphan")
#
# class Sesion(Base):
#     __tablename__ = "sesion"
#     __table_args__ = {"sqlite_autoincrement": True}
#
#     id = Column(Integer, primary_key=True, autoincrement=True)
#     id_paciente = Column(Integer, ForeignKey("paciente.id", ondelete="CASCADE"), nullable=False)
#     fecha = Column(Text, nullable=False)
#     detalle = Column(Text)
#
#     # Relaciones
#     paciente = relationship("Paciente", back_populates="sesiones")
#     notas = relationship("Nota", back_populates="sesion", cascade="all, delete-orphan")
#
# class Nota(Base):
#     __tablename__ = "nota"
#     __table_args__ = {"sqlite_autoincrement": True}
#
#     id = Column(Integer, primary_key=True, autoincrement=True)
#     id_sesion = Column(Integer, ForeignKey("sesion.id", ondelete="CASCADE"), nullable=False)
#     detalle = Column(Text, nullable=False)
#
#     sesion = relationship("Sesion", back_populates="notas")
#
# class Antecedente(Base):
#     __tablename__ = "antecedentes"
#     __table_args__ = {"sqlite_autoincrement": True}
#
#     id = Column(Integer, primary_key=True, autoincrement=True)
#     id_paciente = Column(Integer, ForeignKey("paciente.id", ondelete="CASCADE"), nullable=False)
#     nombre = Column(String(255))  # Nombre original del archivo
#     tipo_mime = Column(String(100))  # Tipo MIME (ej: 'application/pdf')
#     datos = Column(LargeBinary)  # Datos binarios del archivo
#
#     paciente = relationship("Paciente", back_populates="antecedentes")
#
#
#
# #usuario cifrado
# class Usuario(Base):
#     __tablename__ = "usuario"
#
#     id = Column(Integer, primary_key=True, autoincrement=True)
#     nombre = Column(String, nullable=False)
#     username = Column(String, unique=True, nullable=False)
#     hashed_password = Column(String, nullable=False)
#     encrypted_codigo = Column(LargeBinary, nullable=False)
#
#     def set_password(self, password: str):
#         self.hashed_password = pwd_context.hash(password)
#
#     def verify_password(self, password: str) -> bool:
#         return pwd_context.verify(password, self.hashed_password)
#
#     def set_codigo(self, codigo: str):
#         self.encrypted_codigo = fernet.encrypt(codigo.encode())
#
#     def get_codigo(self) -> str:
#         return fernet.decrypt(self.encrypted_codigo).decode()