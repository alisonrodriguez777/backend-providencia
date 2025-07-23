from database.database import Base, engine
from models import models

#creaR todas las tablas que no existan aún en la base de datos
Base.metadata.create_all(bind=engine)
