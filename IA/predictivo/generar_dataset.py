import pandas as pd
import random
import spacy
import re
from spacy.lang.es.stop_words import STOP_WORDS
import os

df = pd.read_csv(r"C:\MP_TG2_PROVIDENCIA\providencia-back\IA\dataset\datos_historicos.csv", encoding="utf-8")

datos = list(zip(df["texto_transcripcion"], df["etiqueta"]))

nlp = spacy.load("es_core_news_lg")
def limpiar_texto(texto):
    texto = texto.lower()
    texto = re.sub(r'\d+', '', texto)  # eliminar números
    texto = re.sub(r'[^\w\s]', '', texto)  # eliminar signos de puntuación
    doc = nlp(texto)
    palabras_limpias = [
        token.lemma_ for token in doc
        if token.text not in STOP_WORDS and not token.is_punct and not token.is_space
    ]
    return ' '.join(palabras_limpias)
df_expandido = pd.DataFrame(datos, columns=['texto_transcripcion', 'etiqueta'])
df_expandido['texto_limpio'] = df_expandido['texto_transcripcion'].apply(limpiar_texto)


print(f"Total de registros: {len(df_expandido)}")
print(f"\nDistribución de etiquetas:")
print(df_expandido['etiqueta'].value_counts().sort_index())


etiquetas_simples = df_expandido[~df_expandido['etiqueta'].str.contains(',')]['etiqueta'].value_counts()
etiquetas_combinadas = df_expandido[df_expandido['etiqueta'].str.contains(',')]['etiqueta'].value_counts()

print(f"\nETIQUETAS SIMPLES")
for etiqueta, count in etiquetas_simples.items():
    print(f"{etiqueta}: {count}")

print(f"\nETIQUETAS COMBINADAS")
for etiqueta, count in etiquetas_combinadas.items():
    print(f"{etiqueta}: {count}")

# GUARDAR COMO CSV
ruta_guardado = os.path.join('..', 'dataset', 'dataset_salud_mental.csv')
df_expandido.to_csv(ruta_guardado, index=False, encoding='utf-8')
print(f"\n Dataset guardado como 'dataset_salud_mental.csv'")
