from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import csv
import os
import re

router = APIRouter()

# Ruta raíz del proyecto (sube un nivel desde routers)
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Carpeta donde estará el CSV
CSV_DIR = os.path.join(ROOT_DIR, "IA", "dataset")
os.makedirs(CSV_DIR, exist_ok=True)

# Archivo CSV dentro de la carpeta correcta
DATASET_FILE = os.path.join(CSV_DIR, "datos_historicos.csv")

class DatasetEntry(BaseModel):
    texto_transcrito: str
    etiqueta: list[str]

def normalize_text(text: str) -> str:
    # Reemplaza saltos de línea y tabs por espacios
    text = re.sub(r"\s+", " ", text)
    # Quita espacios al inicio y final
    return text.strip()

@router.post("/dataset")
async def add_dataset(entry: DatasetEntry):
    try:
        # Normalizar texto y etiquetas
        texto_normalizado = normalize_text(entry.texto_transcrito)
        etiquetas_normalizadas = [normalize_text(e) for e in entry.etiqueta]

        # Crear archivo si no existe
        if not os.path.exists(DATASET_FILE):
            with open(DATASET_FILE, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["id", "texto_transcripcion", "etiqueta"])

        # Leer último id
        last_id = 0
        with open(DATASET_FILE, mode="r", encoding="utf-8") as f:
            reader = list(csv.reader(f))
            if len(reader) > 1:  # hay filas además del encabezado
                last_row = reader[-1]
                last_id = int(last_row[0])

        # Nuevo id
        new_id = last_id + 1

        # Guardar nueva fila
        with open(DATASET_FILE, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([new_id, texto_normalizado, ", ".join(etiquetas_normalizadas)])

        return {"message": "Entrada agregada correctamente", "id": new_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/dataset/search")
async def search_dataset(query: str):
    try:
        if not os.path.exists(DATASET_FILE):
            return {"results": []}

        query_norm = normalize_text(query).lower()
        results = []

        with open(DATASET_FILE, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                texto = row["texto_transcripcion"].lower()

                if query_norm in texto:
                    results.append({
                        "id": row["id"],
                        "texto_transcripcion": row["texto_transcripcion"],
                        "etiqueta": row["etiqueta"]
                    })

        return {"results": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))