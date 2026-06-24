# evaluate_models.py

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


def evaluar_modelos():

    os.makedirs("reports", exist_ok=True)
    os.makedirs("reports/figures", exist_ok=True)

    print("="*60)
    print("COMPARACIÓN DE MODELOS")
    print("="*60)

    # ----------------------------------------
    # Dataset
    # ----------------------------------------

    df = pd.read_csv(
        "data/csv/dataset_final_ml_model.csv"
    )

    # ----------------------------------------
    # Variables categóricas
    # ----------------------------------------

    columnas_categoricas = [

        "sexo",

        "diagnostico"

    ]

    for col in columnas_categoricas:

        le = LabelEncoder()

        df[col] = le.fit_transform(

            df[col].astype(str)

        )

    # ----------------------------------------
    # Variable objetivo
    # ----------------------------------------

    y = df["nivel_prioridad"]

    le_y = LabelEncoder()

    y = le_y.fit_transform(y)

    # ----------------------------------------
    # Variables predictoras
    # ----------------------------------------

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

    # ----------------------------------------
    # Train test split
    # ----------------------------------------

    X_train, X_test, y_train, y_test = train_test_split(

        X,

        y,

        test_size=0.20,

        random_state=42,

        stratify=y

    )

    # ----------------------------------------
    # Modelos
    # ----------------------------------------

    modelos = {

        "Decision Tree":

            DecisionTreeClassifier(

                max_depth=5,

                random_state=42

            ),

        "Random Forest":

            RandomForestClassifier(

                n_estimators=300,

                max_depth=10,

                random_state=42,

                n_jobs=-1

            ),

        "Logistic Regression":

            LogisticRegression(

                solver="lbfgs",

                max_iter=10000,

                random_state=42,

                n_jobs=-1

            ),

        "XGBoost":

            XGBClassifier(

                objective="multi:softmax",

                num_class=len(le_y.classes_),

                n_estimators=300,

                max_depth=6,

                learning_rate=0.05,

                random_state=42,

                n_jobs=-1

            )

    }

    resultados = []

    # ----------------------------------------
    # Evaluación
    # ----------------------------------------

    for nombre, modelo in modelos.items():

        print()

        print("Entrenando", nombre)

        modelo.fit(

            X_train,

            y_train

        )

        y_pred = modelo.predict(

            X_test

        )

        accuracy = accuracy_score(

            y_test,

            y_pred

        )

        precision = precision_score(

            y_test,

            y_pred,

            average="weighted"

        )

        recall = recall_score(

            y_test,

            y_pred,

            average="weighted"

        )

        f1 = f1_score(

            y_test,

            y_pred,

            average="weighted"

        )

        resultados.append({

            "Modelo": nombre,

            "Accuracy": round(accuracy,4),

            "Precision": round(precision,4),

            "Recall": round(recall,4),

            "F1-score": round(f1,4)

        })

    # ----------------------------------------
    # DataFrame resultados
    # ----------------------------------------

    resultados_df = pd.DataFrame(

        resultados

    )

    resultados_df = resultados_df.sort_values(

        by="Accuracy",

        ascending=False

    )

    print()

    print(resultados_df)

    # ----------------------------------------
    # Guardar csv
    # ----------------------------------------

    resultados_df.to_csv(

        "reports/model_comparison.csv",

        index=False

    )

    # ----------------------------------------
    # Gráfico Accuracy
    # ----------------------------------------

    plt.figure(

        figsize=(8,5)

    )

    sns.barplot(

        data=resultados_df,

        x="Accuracy",

        y="Modelo"

    )

    plt.title(

        "Comparación de Accuracy"

    )

    plt.tight_layout()

    plt.savefig(

        "reports/figures/model_comparison_accuracy.png"

    )

    plt.close()

    print()

    print("="*60)
    print("COMPARACIÓN FINALIZADA")
    print("="*60)


if __name__ == "__main__":

    evaluar_modelos()