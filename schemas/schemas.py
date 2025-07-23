# from pydantic import BaseModel
# from datetime import date
# from typing import List, Optional
#
# # -------------------------------
# # Antecedente
# # -------------------------------
# class AntecedenteBase(BaseModel):
#     id_paciente: int
#     nombre: str
#     tipo_mime: str
#
# class AntecedenteCreate(AntecedenteBase):
#     datos: str  # Base64 encoded string
#
# class Antecedente(AntecedenteBase):
#     id: int
#
#     class Config:
#         orm_mode = True
#
# # -------------------------------
# # Nota
# # -------------------------------
# class NotaBase(BaseModel):
#     id_sesion: int
#     detalle: str
#
# class NotaCreate(NotaBase):
#     pass
#
# class Nota(NotaBase):
#     id: int
#
#     class Config:
#         orm_mode = True
#
# # -------------------------------
# # Paciente
# # -------------------------------
# class PacienteBase(BaseModel):
#     nombre: str
#     fecha_nacimiento: date
#     edad: int
#     escolaridad: str
#     unidad_educativa: str
#     fecha_ingreso: date
#     motivo_ingreso: str
#
# class PacienteCreate(PacienteBase):
#     pass
#
# class Paciente(PacienteBase):
#     id: int
#     antecedentes: Optional[List[Antecedente]]  = []  # Relación con antecedentes
#
#     class Config:
#         orm_mode = True
#
# # -------------------------------
# # Sesion
# # -------------------------------
# class SesionBase(BaseModel):
#     id_paciente: int
#     fecha: date
#     detalle: str
#
# class SesionCreate(SesionBase):
#     pass
#
# class Sesion(SesionBase):
#     id: int
#     notas: List[Nota] = []
#     paciente: Optional[Paciente]
#
#     class Config:
#         orm_mode = True
#
#
# # -------------------------------
# # Usuarios
# # -------------------------------
#
# class UsuarioBase(BaseModel):
#     nombre: str
#     username: str
#
# class UsuarioCreate(UsuarioBase):
#     password: str
#     codigo: str
#
# class Usuario(UsuarioBase):
#     id: int
#
#     class Config:
#         from_attributes = True
#
#
#
#
