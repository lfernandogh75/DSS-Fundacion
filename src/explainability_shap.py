# explainability_shap.py

import os
import joblib
import shap
import pandas as pd
import matplotlib.pyplot as plt

# =====================================================
# Crear carpeta para figuras
# =====================================================

os.makedirs(
    "reports/figures",
    exist_ok=True
)

# =====================================================
# Cargar dataset
# =====================================================

df = pd.read_csv(
    "data/csv/dataset_final_ml_model.csv"
)

# =====================================================
# Variable objetivo
# =====================================================

target = "nivel_prioridad"

X = df.drop(
    columns=[target]
)

# =====================================================
# Eliminar identificador si existe
# =====================================================

if "id_beneficiario" in X.columns:
    X = X.drop(
        columns=["id_beneficiario"]
    )

# =====================================================
# Convertir variables categóricas
# =====================================================

X = pd.get_dummies(
    X,
    drop_first=True
)

print()
print("=" * 60)
print("VARIABLES UTILIZADAS")
print("=" * 60)

print(X.columns)

# =====================================================
# Cargar modelo entrenado
# =====================================================

modelo = joblib.load(
    "models/xgboost.pkl"
)

print()
print("=" * 60)
print("MODELO XGBOOST CARGADO")
print("=" * 60)

# =====================================================
# SHAP EXPLAINER
# =====================================================

explainer = shap.TreeExplainer(
    modelo
)

shap_values = explainer.shap_values(
    X
)

print()
print("=" * 60)
print("SHAP CALCULADO")
print("=" * 60)

# =====================================================
# SUMMARY PLOT
# =====================================================

plt.figure()

shap.summary_plot(
    shap_values,
    X,
    show=False
)

plt.tight_layout()

plt.savefig(
    "reports/figures/feature_importance_shap_summary.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# =====================================================
# BAR PLOT
# =====================================================

plt.figure()

shap.summary_plot(
    shap_values,
    X,
    plot_type="bar",
    show=False
)

plt.tight_layout()

plt.savefig(
    "reports/figures/feature_importance_shap_bar.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# =====================================================
# WATERFALL DE UN EJEMPLO
# =====================================================

sample = 0

# Para clasificación multiclase
if isinstance(shap_values, list):

    clase = 0

    explanation = shap.Explanation(

        values=shap_values[clase][sample],

        base_values=explainer.expected_value[clase],

        data=X.iloc[sample],

        feature_names=X.columns

    )

else:

    explanation = shap.Explanation(

        values=shap_values[sample],

        base_values=explainer.expected_value,

        data=X.iloc[sample],

        feature_names=X.columns

    )

plt.figure()

shap.plots.waterfall(
    explanation,
    max_display=15,
    show=False
)

plt.tight_layout()

plt.savefig(
    "reports/figures/shap_waterfall_example.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print()
print("=" * 60)
print("EXPLICABILIDAD SHAP FINALIZADA")
print("=" * 60)