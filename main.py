from fastapi import FastAPI
from database.database import engine, Base
from routers import pacientes, sesiones, notas, speech_to_text, antecedentes, usuarios
from fastapi.middleware.cors import CORSMiddleware
# Crear las tablas en la base de datos
Base.metadata.create_all(bind=engine)


# Crear instancia de FastAPI
app = FastAPI(
    title="API Providencia",
    description="Backend para el proyecto de salud mental 'Providencia'",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Incluir routers
app.include_router(pacientes.router)
app.include_router(sesiones.router)
app.include_router(antecedentes.router)
app.include_router(notas.router)
app.include_router(speech_to_text.router)

app.include_router(usuarios.router)
@app.get("/")
def read_root():
    return {"message": "Bienvenido a la API de Providencia"}
