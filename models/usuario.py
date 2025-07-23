from sqlalchemy import Column, String, Integer, LargeBinary
from database.database import Base
from core.security import pwd_context, fernet
class Usuario(Base):
    __tablename__ = "usuario"
    __table_args__ = {"sqlite_autoincrement": True}
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String, nullable=False)
    username = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    encrypted_codigo = Column(LargeBinary, nullable=False)
    rol = Column(String, nullable=False, default="usuario", server_default="usuario")

    def set_password(self, password: str):
        self.hashed_password = pwd_context.hash(password)

    def verify_password(self, password: str) -> bool:
        return pwd_context.verify(password, self.hashed_password)

    def set_codigo(self, codigo: str):
        self.encrypted_codigo = fernet.encrypt(codigo.encode())

    def get_codigo(self) -> str:
        return fernet.decrypt(self.encrypted_codigo).decode()