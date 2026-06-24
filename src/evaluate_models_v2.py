import os
import numpy as np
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

sns.set_theme(style="whitegrid")

os.makedirs("reports", exist_ok=True)
os.makedirs("reports/figures", exist_ok=True)
os.makedirs("reports/tables", exist_ok=True)

# ==========================================
# DATASET
# ==========================================

df = pd.read_csv(
    "data/csv/dataset_final_ml_model.csv"
)

# ==========================================
# VARIABLES CATEGÓRICAS
# ==========================================

columnas_categoricas = [

    "sexo",

    "diagnostico"

]

for col in columnas_categoricas:

    le = LabelEncoder()

    df[col] = le.fit_transform(
        df[col].astype(str)
    )

# ==========================================
# VARIABLE OBJETIVO
# ==========================================

y = df["nivel_prioridad"]

le_y = LabelEncoder()

y = le_y.fit_transform(y)

# ==========================================
# VARIABLES PREDICTORAS
# ==========================================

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

# ==========================================
# TRAIN TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.20,

    random_state=42,

    stratify=y

)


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

            random_state=42

        ),

    "XGBoost":

        XGBClassifier(

            objective="multi:softmax",

            num_class=len(le_y.classes_),

            n_estimators=300,

            max_depth=6,

            learning_rate=0.05,

            subsample=0.8,

            colsample_bytree=0.8,

            random_state=42,

            n_jobs=-1

        )

}
resultados = []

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

    resultados.append({

        "Modelo": nombre,

        "Accuracy":

            round(

                accuracy_score(

                    y_test,

                    y_pred

                ),

                4

            ),

        "Precision":

            round(

                precision_score(

                    y_test,

                    y_pred,

                    average="weighted"

                ),

                4

            ),

        "Recall":

            round(

                recall_score(

                    y_test,

                    y_pred,

                    average="weighted"

                ),

                4

            ),

        "F1-score":

            round(

                f1_score(

                    y_test,

                    y_pred,

                    average="weighted"

                ),

                4

            )

    })

resultados_df = pd.DataFrame(

    resultados

)

resultados_df = resultados_df.sort_values(

    by="Accuracy",

    ascending=False

)

print(resultados_df)

resultados_df.to_csv(

    "reports/tables/model_comparison.csv",

    index=False

)

plt.figure(figsize=(8,5))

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

    "reports/figures/accuracy_models.png"

)

plt.close()

plt.figure(figsize=(8,5))

sns.barplot(

    data=resultados_df,

    x="Precision",

    y="Modelo"

)

plt.title(

    "Comparación de Precision"

)

plt.tight_layout()

plt.savefig(

    "reports/figures/precision_models.png"

)

plt.close()

plt.figure(figsize=(8,5))

sns.barplot(

    data=resultados_df,

    x="Recall",

    y="Modelo"

)

plt.title(

    "Comparación de Recall"

)

plt.tight_layout()

plt.savefig(

    "reports/figures/recall_models.png"

)

plt.close()
plt.figure(figsize=(8,5))

sns.barplot(

    data=resultados_df,

    x="F1-score",

    y="Modelo"

)

plt.title(

    "Comparación de F1-score"

)

plt.tight_layout()

plt.savefig(

    "reports/figures/f1_models.png"

)

plt.close()