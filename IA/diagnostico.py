from llama_cpp import Llama
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR,'models', "LFM2-1.2B-Q6_K.gguf")

PROMPT_TEMPLATE = """
Eres un psicólogo clínico especializado en salud mental infantil.

Se te proporcionará un texto que proviene de una sesión terapéutica o una narración introspectiva hecha por una niña o adolescente. Tu tarea es analizar ese contenido desde una perspectiva clínica.

El texto puede estar escrito en forma de monólogo, sin formato de diálogo explícito, pero aun así puede contener información emocional relevante.

Si el texto no contiene ningún tipo de contenido emocional, psicológico o conductual relacionado con salud mental, responde únicamente con:
"No se ha detectado una sesión terapéutica válida para analizar."

De lo contrario, realiza lo siguiente:

1. Detecta si hay signos de: **depresión**, **mala conducta**, **baja autoestima** (pueden coexistir o no estar presentes).
2. Si se detectan señales, entrega:
   - **Diagnóstico preliminar:** lista clara de signos detectados (solo los realmente presentes).
   - **Puntos clave:** 2 a 5 frases que resuman el contenido emocional/conductual.
   - **Recomendaciones al terapeuta:** pasos sugeridos para el tratamiento o exploración clínica.

Texto de la sesión:
{text}
"""

def generar_diagnostico(texto_sesion: str) -> str:
    modelo = Llama(
        model_path=MODEL_PATH,
        n_ctx=4096,
        n_threads=4,
        use_mmap=True,
        use_mlock=False,
        verbose=False
    )

    prompt = PROMPT_TEMPLATE.format(text=texto_sesion.strip())

    respuesta = modelo.create_chat_completion(
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1024,
        temperature=0.4,
        top_p=0.9
    )["choices"][0]["message"]["content"].strip()

    # Post-procesamiento: detectar marcadores
    if "No se ha detectado una sesión terapéutica válida para analizar" in respuesta:
        return "Sesión inválida: el modelo no identificó una transcripción clínica válida."
    else:
        return respuesta
