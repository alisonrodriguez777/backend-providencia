from sqlalchemy import Column, String, Integer, LargeBinary
from database.database import Base
from core.security import pwd_context, fernet
class Usuario(Base):
    __tablename__ = "usuario"
    __table_args__ = {"sqlite_autoincrement": True}
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String, nullable=False)
    username = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    codigo = Column(LargeBinary, nullable=False)
    rol = Column(String, nullable=True, default="usuario", server_default="usuario")

    def set_password(self, password: str):
        self.password = pwd_context.hash(password)

    def verify_password(self, password: str) -> bool:
        return pwd_context.verify(password, self.password)

    def set_codigo(self, codigo: str):
        self.codigo = fernet.encrypt(codigo.encode())

    def get_codigo(self) -> str:
        return fernet.decrypt(self.codigo).decode()