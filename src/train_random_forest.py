# train_random_forest.py

import os
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)


def entrenar_random_forest():

    os.makedirs("models", exist_ok=True)
    os.makedirs("reports/figures", exist_ok=True)

    print("=" * 60)
    print("ENTRENAMIENTO RANDOM FOREST")
    print("=" * 60)

    # ---------------------------------------------------
    # Cargar dataset
    # ---------------------------------------------------

    df = pd.read_csv(
        "data/csv/dataset_final_ml_model.csv"
    )

    # ---------------------------------------------------
    # Variable objetivo
    # ---------------------------------------------------

    y = df["nivel_prioridad"]

    # ---------------------------------------------------
    # Variables categóricas
    # ---------------------------------------------------

    columnas_categoricas = [

        "sexo",

        "diagnostico"

    ]

    label_encoders = {}

    for col in columnas_categoricas:

        le = LabelEncoder()

        df[col] = le.fit_transform(

            df[col].astype(str)

        )

        label_encoders[col] = le

    # ---------------------------------------------------
    # Codificar variable objetivo
    # ---------------------------------------------------

    le_y = LabelEncoder()

    y = le_y.fit_transform(y)

    # ---------------------------------------------------
    # Variables predictoras
    # ---------------------------------------------------

    X = df.drop(

        columns=[

            "id_beneficiario",

            "nombre",

            "cuidador_principal",

            "telefono",

            "fecha_registro",

            "id_priorizacion",

            "nivel_prioridad"

        ],

        errors="ignore"

    )

    # ---------------------------------------------------
    # División entrenamiento y prueba
    # ---------------------------------------------------

    X_train, X_test, y_train, y_test = train_test_split(

        X,

        y,

        test_size=0.20,

        random_state=42,

        stratify=y

    )

    # ---------------------------------------------------
    # Modelo Random Forest
    # ---------------------------------------------------

    modelo = RandomForestClassifier(

        n_estimators=300,

        max_depth=10,

        min_samples_split=5,

        min_samples_leaf=2,

        random_state=42,

        n_jobs=-1

    )

    modelo.fit(

        X_train,

        y_train

    )

    # ---------------------------------------------------
    # Predicción
    # ---------------------------------------------------

    y_pred = modelo.predict(X_test)

    # ---------------------------------------------------
    # Accuracy
    # ---------------------------------------------------

    accuracy = accuracy_score(

        y_test,

        y_pred

    )

    print()

    print("Accuracy:")

    print(round(accuracy, 4))

    print()

    print("Classification Report")

    print(

        classification_report(

            y_test,

            y_pred,

            target_names=le_y.classes_

        )

    )

    # ---------------------------------------------------
    # Matriz de confusión
    # ---------------------------------------------------

    cm = confusion_matrix(

        y_test,

        y_pred

    )

    disp = ConfusionMatrixDisplay(

        confusion_matrix=cm,

        display_labels=le_y.classes_

    )

    disp.plot()

    plt.title(

        "Random Forest - Matriz de Confusión"

    )

    plt.savefig(

        "reports/figures/confusion_matrix_random_forest.png"

    )

    plt.close()

    # ---------------------------------------------------
    # Importancia de variables
    # ---------------------------------------------------

    importancia = pd.DataFrame({

        "Variable": X.columns,

        "Importancia": modelo.feature_importances_

    })

    importancia = importancia.sort_values(

        by="Importancia",

        ascending=False

    )

    print()

    print("TOP 20 VARIABLES MÁS IMPORTANTES")

    print()

    print(

        importancia.head(20)

    )

    # ---------------------------------------------------
    # Gráfico importancia
    # ---------------------------------------------------

    plt.figure(

        figsize=(10,8)

    )

    sns.barplot(

        data=importancia.head(20),

        x="Importancia",

        y="Variable"

    )

    plt.title(

        "Importancia de Variables - Random Forest"

    )

    plt.tight_layout()

    plt.savefig(

        "reports/figures/feature_importance_random_forest.png"

    )

    plt.close()

    # ---------------------------------------------------
    # Guardar modelo
    # ---------------------------------------------------

    joblib.dump(

        modelo,

        "models/random_forest.pkl"

    )

    joblib.dump(

        le_y,

        "models/label_encoder_y.pkl"

    )

    print()

    print("=" * 60)

    print("MODELO RANDOM FOREST GUARDADO")

    print("=" * 60)


if __name__ == "__main__":

    entrenar_random_forest()