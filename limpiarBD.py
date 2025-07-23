# limpiarBD.py
from sqlalchemy import create_engine, MetaData, text
from sqlalchemy.orm import sessionmaker
from database.database import Base, engine
from models import models


def clear_all_tables():
    # Crear sesión
    Session = sessionmaker(bind=engine)
    session = Session()

    try:

        metadata = MetaData()
        metadata.reflect(bind=engine)


        session.execute(text("PRAGMA foreign_keys=OFF"))


        for table in reversed(metadata.sorted_tables):
            session.execute(table.delete())


        session.execute(text("PRAGMA foreign_keys=ON"))

        session.commit()
        print("Todos los registros han sido eliminados exitosamente.")

    except Exception as e:
        session.rollback()
        print(f"Error al limpiar las tablas: {e}")
    finally:
        session.close()


if __name__ == "__main__":
    print("ADVERTENCIA: Esto eliminará TODOS los registros de todas las tablas.")
    confirmacion = input("¿Estás seguro de que quieres continuar? (s/n): ")
    if confirmacion.lower() == 's':
        clear_all_tables()
    else:
        print("Operación cancelada.")