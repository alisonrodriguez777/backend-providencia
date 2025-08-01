from llama_cpp import Llama
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR,'models', "LFM2-1.2B-Q6_K.gguf")

PROMPT_TEMPLATE = """
Eres un psicólogo experto en niños. Analiza esta sesión y genera un informe con:
1. Puntos clave (3-5 frases resumen).
2. Señales detectadas (depresión, ansiedad, etc.).
3. Recomendaciones concretas para el terapeuta.

Sesión:
{text}
"""

def generar_diagnostico(texto_sesion: str) -> str:
    modelo = Llama(
        model_path=MODEL_PATH,
        n_ctx=2048,
        n_threads=4,
        use_mmap=True,
        use_mlock=False,
        verbose=False
    )

    prompt = PROMPT_TEMPLATE.format(text=texto_sesion)
    respuesta = modelo.create_chat_completion(
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )["choices"][0]["message"]["content"]
    return respuesta
