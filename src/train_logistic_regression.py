# train_logistic_regression.py

import os
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)


def entrenar_logistic_regression():

    os.makedirs("models", exist_ok=True)
    os.makedirs("reports/figures", exist_ok=True)

    print("=" * 60)
    print("ENTRENAMIENTO REGRESIÓN LOGÍSTICA")
    print("=" * 60)

    # -------------------------------------------------
    # Cargar dataset
    # -------------------------------------------------

    df = pd.read_csv(
        "data/csv/dataset_final_ml_model.csv"
    )

    # -------------------------------------------------
    # Variable objetivo
    # -------------------------------------------------

    y = df["nivel_prioridad"]

    # -------------------------------------------------
    # Variables categóricas
    # -------------------------------------------------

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

    # -------------------------------------------------
    # Codificar variable objetivo
    # -------------------------------------------------

    le_y = LabelEncoder()

    y = le_y.fit_transform(y)

    # -------------------------------------------------
    # Variables predictoras
    # -------------------------------------------------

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

    # -------------------------------------------------
    # División entrenamiento y prueba
    # -------------------------------------------------

    X_train, X_test, y_train, y_test = train_test_split(

        X,

        y,

        test_size=0.20,

        random_state=42,

        stratify=y

    )

    # -------------------------------------------------
    # Modelo
    # -------------------------------------------------

    modelo = LogisticRegression(

    solver="lbfgs",

    max_iter=10000,

    random_state=42,

    n_jobs=-1

)


    modelo.fit(

        X_train,

        y_train

    )

    # -------------------------------------------------
    # Predicciones
    # -------------------------------------------------

    y_pred = modelo.predict(

        X_test

    )

    # -------------------------------------------------
    # Accuracy
    # -------------------------------------------------

    accuracy = accuracy_score(

        y_test,

        y_pred

    )

    print()

    print("Accuracy")

    print(round(accuracy,4))

    print()

    print("Classification Report")

    print(

        classification_report(

            y_test,

            y_pred,

            target_names=le_y.classes_

        )

    )

    # -------------------------------------------------
    # Matriz de confusión
    # -------------------------------------------------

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

        "Matriz de Confusión - Regresión Logística"

    )

    plt.savefig(

        "reports/figures/confusion_matrix_logistic_regression.png"

    )

    plt.close()

    # -------------------------------------------------
    # Coeficientes
    # -------------------------------------------------

    coeficientes = pd.DataFrame(

        modelo.coef_.T,

        index=X.columns,

        columns=le_y.classes_

    )

    coeficientes.to_csv(

        "reports/logistic_coefficients.csv"

    )

    # -------------------------------------------------
    # Guardar modelo
    # -------------------------------------------------

    joblib.dump(

        modelo,

        "models/logistic_regression.pkl"

    )

    print()

    print("=" * 60)
    print("MODELO REGRESIÓN LOGÍSTICA GUARDADO")
    print("=" * 60)


if __name__ == "__main__":

    entrenar_logistic_regression()