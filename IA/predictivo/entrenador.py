import os

import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.multioutput import MultiOutputClassifier
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
import joblib
import warnings

warnings.filterwarnings('ignore')

# Descargar stopwords si no están
nltk.download('stopwords', quiet=True)


class ClasificadorSaludMental:
    def __init__(self):
        self.vectorizador = None
        self.modelo = None
        self.mlb = None
        self.es_multietiqueta = False
        self.clases = None

    def cargar_datos(self, archivo='dataset_salud_mental.csv'):
        ruta_dataset = os.path.join('..', 'dataset', archivo)
        df = pd.read_csv(ruta_dataset).dropna()
        df['texto_limpio'] = df['texto_transcripcion'].apply(self.limpiar_texto)
        df['etiquetas_lista'] = df['etiqueta'].apply(lambda x: [e.strip() for e in x.split(',')])
        self.es_multietiqueta = any(df['etiquetas_lista'].apply(lambda x: len(x) > 1))
        return df

    def limpiar_texto(self, texto):
        texto = str(texto).lower()
        texto = re.sub(r'[^\w\s]', ' ', texto)
        texto = re.sub(r'\s+', ' ', texto).strip()
        stop_words = set(stopwords.words('spanish'))
        palabras = texto.split()
        palabras_filtradas = [p for p in palabras if p not in stop_words and len(p) > 2]
        return ' '.join(palabras_filtradas)

    def vectorizar(self, X):
        self.vectorizador = TfidfVectorizer(
            max_features=8000,
            ngram_range=(1, 3),
            min_df=2,
            max_df=0.85,
            sublinear_tf=True
        )
        return self.vectorizador.fit_transform(X)

    def entrenar_modelo(self, df):
        X = self.vectorizar(df['texto_limpio'])

        if self.es_multietiqueta:
            self.mlb = MultiLabelBinarizer()
            y = self.mlb.fit_transform(df['etiquetas_lista'])
            self.clases = self.mlb.classes_
        else:
            y = df['etiqueta']
            self.clases = sorted(df['etiqueta'].unique())

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=None if self.es_multietiqueta else y
        )

        modelos = {
           'LogisticRegression': LogisticRegression(max_iter=2000, class_weight='balanced'),
#          'RandomForest': RandomForestClassifier(n_estimators=200, class_weight='balanced'),
#          'GradientBoosting': GradientBoostingClassifier(n_estimators=100)
        }

        mejor_modelo = None
        mejor_score = 0
        for nombre, modelo in modelos.items():
            base = MultiOutputClassifier(modelo) if self.es_multietiqueta else modelo
            score = cross_val_score(
                base, X_train, y_train,
                cv=5, scoring='f1_weighted', n_jobs=-1
            ).mean()

            if score > mejor_score:
                mejor_score = score
                mejor_modelo = base

        self.modelo = mejor_modelo
        self.modelo.fit(X_train, y_train)

        self.evaluar(X_test, y_test)
        self.guardar_modelo()

    def evaluar(self, X_test, y_test):
        y_pred = self.modelo.predict(X_test)
        if self.es_multietiqueta:
            print("Evaluación multi-etiqueta")
            print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}") #porcentaje general de aciertos.
            print(f"F1-score (weighted): {f1_score(y_test, y_pred, average='weighted'):.3f}") # una combinación de precision y recall (es útil cuando las clases no están balanceadas).
            print(f"Precision: {precision_score(y_test, y_pred, average='weighted'):.3f}") # cuantos verdaderos positivos
            print(f"Recall: {recall_score(y_test, y_pred, average='weighted'):.3f}") #de todas las veces que realmente era positivos, cuantas encontro el modelo
        else:
            print("Evaluación multi-clase")
            print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}")
            print(f"F1-score (weighted): {f1_score(y_test, y_pred, average='weighted'):.3f}")
            print(f"Precision: {precision_score(y_test, y_pred, average='weighted'):.3f}")
            print(f"Recall: {recall_score(y_test, y_pred, average='weighted'):.3f}")

    def guardar_modelo(self, prefijo='modelo_salud_mental'):
        ruta_modelos = os.path.join('..', 'models')
        joblib.dump(self.modelo, os.path.join(ruta_modelos, f'{prefijo}_modelo.pkl'))
        joblib.dump(self.vectorizador, os.path.join(ruta_modelos, f'{prefijo}_vectorizador.pkl'))
        if self.es_multietiqueta:
            joblib.dump(self.mlb, os.path.join(ruta_modelos, f'{prefijo}_label_binarizer.pkl'))
        joblib.dump({
            'es_multietiqueta': self.es_multietiqueta,
            'clases': list(self.clases)
        }, os.path.join(ruta_modelos, f'{prefijo}_metadatos.pkl'))
        print(f"Modelos guardados correctamente en: '{ruta_modelos}'")

if __name__ == "__main__":
    print("ENTRENANDO MODELO DE SALUD MENTAL INFANTIL\n")
    clasificador = ClasificadorSaludMental()
    df = clasificador.cargar_datos('dataset_salud_mental.csv')
    clasificador.entrenar_modelo(df)
