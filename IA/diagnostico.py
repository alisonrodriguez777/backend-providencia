from llama_cpp import Llama
import os
import joblib
import numpy as np
from typing import Dict
from sentence_transformers import SentenceTransformer
# definición de rutas donde se guardan los modelos y recursos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'models', "LFM2-1.2B-Q6_K.gguf")

# Rutas de los modelos entrenados
MODELO_SALUD_MENTAL = os.path.join(BASE_DIR, 'models', 'modelo_salud_mental_modelo_svm.pkl')
VECTORIZADOR = os.path.join(BASE_DIR, 'models', 'modelo_salud_mental_vectorizador_svm.pkl')
LABEL_BINARIZER = os.path.join(BASE_DIR, 'models', 'modelo_salud_mental_label_binarizer.pkl')
METADATOS = os.path.join(BASE_DIR, 'models', 'modelo_salud_mental_metadatos_svm.pkl')

#Ajusta las probabilidades para que la clase con más peso se vea más diferenciada frente a las demás
def ajustar_probabilidades(probabilidades, factor=3.0):

    # Eleva las probabilidades a una potencia para hacer más extrema la clase ganadora.

    probs_ajustadas = np.power(probabilidades, factor)
    probs_ajustadas /= np.sum(probs_ajustadas)  # normalizar a suma 1
    return probs_ajustadas

# clase encragada de cargar los modelos entrenador y generar las predicciones
class ModeloPrediccion:
    def __init__(self):
        self.modelo = None
        self.vectorizador = None
        self.label_binarizer = None
        self.metadatos = None
        self._cargar_modelos()

    def _cargar_modelos(self):
        try:
            self.modelo = joblib.load(MODELO_SALUD_MENTAL)
            self.label_binarizer = joblib.load(LABEL_BINARIZER) if os.path.exists(LABEL_BINARIZER) else None
            self.metadatos = joblib.load(METADATOS)
        except Exception as e:
            raise Exception(f"Error al cargar modelos: {e}")

    def predecir(self, texto: str) -> Dict:
        modelo_bert = SentenceTransformer('all-MiniLM-L6-v2')
        texto_vectorizado = modelo_bert.encode([texto])

        if not hasattr(self.modelo, "predict_proba"):
            raise Exception("El modelo no soporta predict_proba()")

        probabilidades = self.modelo.predict_proba(texto_vectorizado)

        if isinstance(probabilidades, list): #  Si es multietiqueta (varios resultados)
            # algunos clasificadores multietiqueta devuelven lista de arrays
            probabilidades = np.array([p[0, 1] if p.shape[1] > 1 else p[0, 0] for p in probabilidades])
        else:
            probabilidades = probabilidades[0]  # tomar la fila única

        # Ajustar probabilidades para hacerlas más "extremas"
        probabilidades = ajustar_probabilidades(probabilidades, factor=3.0)

        prob_dict = {}  # dccionario para guardar {clase: probabilidad}
        if self.label_binarizer:
            clases = self.label_binarizer.classes_  # Si existe label_binarizer, toma las clases desde allí
        else:
            clases = self.metadatos['clases']  # caso contrario, usa metadatos

        for i, clase in enumerate(clases):  # recorre las clases y asigna su probabilidad
            prob_dict[clase] = float(probabilidades[i] * 100) # Convierte a porcentaje

        condicion_principal = max(prob_dict, key=prob_dict.get) # clase con mayor probabilidad
        return {
            'condiciones_detectadas': [condicion_principal.upper()] if prob_dict[condicion_principal] > 50 else [],
            'condicion_principal': condicion_principal.upper(), # clase más probable
            'todas_probabilidades': prob_dict # todas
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


def generar_diagnostico(texto_sesion: str) -> str: # recibe la transcripción de una sesión y devuelve un informe
    try:
        modelo_pred = ModeloPrediccion() # carga
        resultado_pred = modelo_pred.predecir(texto_sesion) # prediccion de prob

        probabilidades_ordenadas = sorted( #ordenamiemto ><
            resultado_pred['todas_probabilidades'].items(),
            key=lambda x: x[1],
            reverse=True
        )

        prediccion_md = "## Predicción\n" # Texto inicial
        if resultado_pred['condiciones_detectadas']:
            prediccion_md += f"**Condiciones detectadas:** {', '.join(resultado_pred['condiciones_detectadas'])}\n"
            prediccion_md += f"**Condición principal:** {resultado_pred['condicion_principal']}\n"
        else:
            prediccion_md += "No se detectaron condiciones con alta probabilidad\n"

        prediccion_md += "\n**Probabilidades por condición:**\n"
        for condicion, prob in probabilidades_ordenadas: # Agrega todas las probabilidades al reporte
            prediccion_md += f"- {condicion}: {prob:.1f}%\n"

        # inicializar LLM
        modelo_llm = Llama(
            model_path=MODEL_PATH,
            n_ctx=4096,
            n_threads=4,
            use_mmap=True,
            use_mlock=False,
            verbose=False
        )

        prompt = PROMPT_TEMPLATE_LLM.format(text=texto_sesion.strip())  # inserta el texto en la plantilla
        respuesta_llm = modelo_llm.create_chat_completion( # llama al modelo
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1024,
            temperature=0.3,
            top_p=0.85
        )["choices"][0]["message"]["content"].strip()

        return f"{prediccion_md}\n\n{respuesta_llm}"   # combina SVM + LLM en un reporte final

    except Exception as e:
        return f"ERROR: {str(e)}"
