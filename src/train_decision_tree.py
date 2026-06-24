# train_decision_tree.py

import os
import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from sklearn.tree import (
    DecisionTreeClassifier,
    plot_tree
)


def entrenar_decision_tree():

    os.makedirs("models", exist_ok=True)
    os.makedirs("reports/figures", exist_ok=True)

    print("="*60)
    print("ENTRENAMIENTO ÁRBOL DE DECISIÓN")
    print("="*60)

    # ------------------------------------------------
    # Cargar dataset
    # ------------------------------------------------

    df = pd.read_csv(
        "data/csv/dataset_final_ml_model.csv"
    )

    # ------------------------------------------------
    # Variable objetivo
    # ------------------------------------------------

    y = df["nivel_prioridad"]

    # ------------------------------------------------
    # Variables categóricas
    # ------------------------------------------------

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

    # ------------------------------------------------
    # Codificar variable objetivo
    # ------------------------------------------------

    le_y = LabelEncoder()

    y = le_y.fit_transform(y)

    # ------------------------------------------------
    # Variables predictoras
    # ------------------------------------------------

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

    # ------------------------------------------------
    # División entrenamiento y prueba
    # ------------------------------------------------

    X_train, X_test, y_train, y_test = train_test_split(

        X,

        y,

        test_size=0.2,

        random_state=42,

        stratify=y

    )

    # ------------------------------------------------
    # Modelo
    # ------------------------------------------------

    modelo = DecisionTreeClassifier(

        max_depth=5,

        random_state=42

    )

    modelo.fit(

        X_train,

        y_train

    )

    # ------------------------------------------------
    # Predicción
    # ------------------------------------------------

    y_pred = modelo.predict(X_test)

    # ------------------------------------------------
    # Métricas
    # ------------------------------------------------

    accuracy = accuracy_score(

        y_test,

        y_pred

    )

    print()

    print("Accuracy:")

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

    # ------------------------------------------------
    # Matriz de confusión
    # ------------------------------------------------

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

        "Matriz de Confusión - Árbol de Decisión"

    )

    plt.savefig(

        "reports/figures/confusion_matrix_decision_tree.png"

    )

    plt.close()

    # ------------------------------------------------
    # Visualizar árbol
    # ------------------------------------------------

    plt.figure(

        figsize=(20,10)

    )

    plot_tree(

        modelo,

        feature_names=X.columns,

        class_names=le_y.classes_,

        filled=True,

        fontsize=8

    )

    plt.savefig(

        "reports/figures/arbol_decision.png"

    )

    plt.close()

    # ------------------------------------------------
    # Importancia de variables
    # ------------------------------------------------

    importancia = pd.DataFrame({

        "Variable": X.columns,

        "Importancia": modelo.feature_importances_

    })

    importancia = importancia.sort_values(

        by="Importancia",

        ascending=False

    )

    print()

    print("Top 15 variables más importantes")

    print()

    print(

        importancia.head(15)

    )

    # ------------------------------------------------
    # Guardar modelo
    # ------------------------------------------------

    joblib.dump(

        modelo,

        "models/decision_tree.pkl"

    )

    joblib.dump(

        le_y,

        "models/label_encoder_y.pkl"

    )

    print()

    print("="*60)

    print("MODELO GUARDADO CORRECTAMENTE")

    print("="*60)


if __name__ == "__main__":

    entrenar_decision_tree()