from llama_cpp import Llama
import os
import joblib
import numpy as np
from typing import Dict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'models', "LFM2-1.2B-F16.gguf")

# Rutas de los modelos entrenados
MODELO_SALUD_MENTAL = os.path.join(BASE_DIR, 'models', 'modelo_salud_mental_modelo.pkl')
VECTORIZADOR = os.path.join(BASE_DIR, 'models', 'modelo_salud_mental_vectorizador.pkl')
LABEL_BINARIZER = os.path.join(BASE_DIR, 'models', 'modelo_salud_mental_label_binarizer.pkl')
METADATOS = os.path.join(BASE_DIR, 'models', 'modelo_salud_mental_metadatos.pkl')


class ModeloPrediccion:
    """Clase para cargar y usar los modelos entrenados de salud mental"""

    def __init__(self):
        self.modelo = None
        self.vectorizador = None
        self.label_binarizer = None
        self.metadatos = None
        self._cargar_modelos()

    def _cargar_modelos(self):
        try:
            self.modelo = joblib.load(MODELO_SALUD_MENTAL)
            self.vectorizador = joblib.load(VECTORIZADOR)
            self.label_binarizer = joblib.load(LABEL_BINARIZER) if os.path.exists(LABEL_BINARIZER) else None
            self.metadatos = joblib.load(METADATOS)
        except Exception as e:
            raise Exception(f"Error al cargar modelos: {e}")

    def predecir(self, texto: str) -> Dict:
        texto_vectorizado = self.vectorizador.transform([texto])

        if not hasattr(self.modelo, "predict_proba"):
            raise Exception("El modelo no soporta predict_proba()")

        probabilidades = self.modelo.predict_proba(texto_vectorizado)
        prob_dict = {}

        if self.label_binarizer:
            clases = self.label_binarizer.classes_
            for i, clase in enumerate(clases):
                prob_media = np.mean(probabilidades[i], axis=0) if isinstance(probabilidades, list) else probabilidades[:, i]
                prob_dict[clase] = float(prob_media[1] * 100 if prob_media.ndim > 0 else prob_media * 100)
        else:
            clases = self.metadatos['clases']
            for i, clase in enumerate(clases):
                prob_dict[clase] = float(probabilidades[0][i] * 100)

        condicion_principal = max(prob_dict, key=prob_dict.get)
        return {
            'condiciones_detectadas': [condicion_principal.upper()] if prob_dict[condicion_principal] > 50 else [],
            'condicion_principal': condicion_principal.upper(),
            'todas_probabilidades': prob_dict
        }


PROMPT_TEMPLATE_LLM = """
Eres un psicólogo clínico especializado en salud mental infantil y adolescente.
Analiza el siguiente texto:

## Puntos clave
- (Lista de puntos clave)

## Señales detectadas
- (Lista de señales relevantes)

## Recomendaciones
- (Lista de recomendaciones específicas)

Texto:
{text}
"""


def generar_diagnostico(texto_sesion: str) -> str:
    try:
        # 1. Predicción independiente
        modelo_pred = ModeloPrediccion()
        resultado_pred = modelo_pred.predecir(texto_sesion)

        probabilidades_ordenadas = sorted(
            resultado_pred['todas_probabilidades'].items(),
            key=lambda x: x[1],
            reverse=True
        )

        prediccion_md = "## Predicción\n"
        if resultado_pred['condiciones_detectadas']:
            prediccion_md += f"**Condiciones detectadas:** {', '.join(resultado_pred['condiciones_detectadas'])}\n"
            prediccion_md += f"**Condición principal:** {resultado_pred['condicion_principal']}\n"
        else:
            prediccion_md += "No se detectaron condiciones con alta probabilidad\n"

        prediccion_md += "\n**Probabilidades por condición:**\n"
        for condicion, prob in probabilidades_ordenadas:
            prediccion_md += f"- {condicion}: {prob:.1f}%\n"

        # 2. Análisis con LLM independiente
        modelo_llm = Llama(
            model_path=MODEL_PATH,
            n_ctx=4096,
            n_threads=4,
            use_mmap=True,
            use_mlock=False,
            verbose=False
        )

        prompt = PROMPT_TEMPLATE_LLM.format(text=texto_sesion.strip())
        respuesta_llm = modelo_llm.create_chat_completion(
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1024,
            temperature=0.3,
            top_p=0.85
        )["choices"][0]["message"]["content"].strip()

        # 3. Combinar resultados
        return f"{prediccion_md}\n\n{respuesta_llm}"

    except Exception as e:
        return f"ERROR: {str(e)}"
