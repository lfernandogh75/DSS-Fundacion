# ==========================================
# EDA_V3.PY
# DSS-FUNDACIÓN
# ==========================================

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# CONFIGURACIÓN GENERAL
# ==========================================

sns.set_theme(style="whitegrid")

plt.rcParams["figure.figsize"] = (8, 5)
plt.rcParams["savefig.dpi"] = 300

# ==========================================
# CREAR CARPETAS
# ==========================================

os.makedirs("reports", exist_ok=True)
os.makedirs("reports/figures", exist_ok=True)
os.makedirs("reports/tables", exist_ok=True)

# ==========================================
# CARGAR DATASET
# ==========================================

df = pd.read_csv(
    "data/csv/dataset_final_ml_model.csv"
)

# ==========================================
# INFORMACIÓN GENERAL
# ==========================================

print("=" * 60)
print("INFORMACIÓN GENERAL")
print("=" * 60)

print(df.info())

# ==========================================
# DIMENSIONES
# ==========================================

n_registros = df.shape[0]
n_variables = df.shape[1]

# ==========================================
# VARIABLES NUMÉRICAS Y CATEGÓRICAS
# ==========================================

variables_numericas = df.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

variables_categoricas = df.select_dtypes(
    include=["object"]
).columns.tolist()

# ==========================================
# ESTADÍSTICAS DESCRIPTIVAS
# ==========================================

estadisticas = df.describe()

estadisticas.to_csv(
    "reports/tables/estadisticas_descriptivas.csv"
)

# ==========================================
# VALORES NULOS
# ==========================================

valores_nulos = df.isnull().sum()

valores_nulos.to_csv(
    "reports/tables/valores_nulos.csv"
)

# ==========================================
# DISTRIBUCIÓN DE PRIORIDADES
# ==========================================

prioridad = df["nivel_prioridad"].value_counts()

prioridad.to_csv(
    "reports/tables/distribucion_prioridad.csv"
)

prioridad_pct = round(

    df["nivel_prioridad"]
    .value_counts(normalize=True)
    * 100,

    2

)

prioridad_pct.to_csv(
    "reports/tables/distribucion_prioridad_porcentaje.csv"
)

# ==========================================
# DISTRIBUCIÓN POR SEXO
# ==========================================

sexo = df["sexo"].value_counts()

sexo.to_csv(
    "reports/tables/distribucion_sexo.csv"
)

# ==========================================
# DISTRIBUCIÓN POR DIAGNÓSTICO
# ==========================================

diagnostico = df["diagnostico"].value_counts()

diagnostico.to_csv(
    "reports/tables/distribucion_diagnostico.csv"
)

# ==========================================
# MATRIZ DE CORRELACIÓN
# ==========================================

numericas = df.select_dtypes(
    include=["int64", "float64"]
)

correlacion = numericas.corr()

correlacion.to_csv(
    "reports/tables/matriz_correlacion.csv"
)

# ==========================================
# RESUMEN AUTOMÁTICO
# ==========================================

with open(
        "reports/eda_summary.txt",
        "w",
        encoding="utf-8"
) as f:

    f.write(
        "=====================================\n"
    )

    f.write(
        "EDA DSS-FUNDACIÓN\n"
    )

    f.write(
        "=====================================\n\n"
    )

    f.write(
        f"Número de registros: {n_registros}\n"
    )

    f.write(
        f"Número de variables: {n_variables}\n\n"
    )

    f.write(
        f"Variables numéricas: {len(variables_numericas)}\n"
    )

    f.write(
        f"Variables categóricas: {len(variables_categoricas)}\n\n"
    )

    f.write(
        "Variables categóricas:\n"
    )

    for v in variables_categoricas:

        f.write(
            f"- {v}\n"
        )

    f.write("\n")

    f.write(
        "Distribución porcentual de prioridades:\n\n"
    )

    f.write(
        prioridad_pct.to_string()
    )

print()

print("=" * 60)
print("PARTE 1 COMPLETADA")
print("=" * 60)

print()

print("Tablas generadas en:")
print("reports/tables")

print()

print("Resumen generado:")
print("reports/eda_summary.txt")



# ==========================================
# FIGURA 4.2
# DISTRIBUCIÓN DEL NIVEL DE PRIORIDAD
# ==========================================

plt.figure()

ax = sns.countplot(
    data=df,
    x="nivel_prioridad"
)

for p in ax.patches:

    ax.annotate(
        f"{p.get_height()}",
        (
            p.get_x() + p.get_width()/2,
            p.get_height()
        ),
        ha="center"
    )

plt.title(
    "Distribución del Nivel de Prioridad"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/distribucion_prioridad.png"
)

plt.close()


# ==========================================
# FIGURA 4.3
# DISTRIBUCIÓN DE EDAD
# ==========================================

plt.figure()

sns.histplot(
    df["edad"],
    bins=20,
    kde=True
)

plt.title(
    "Distribución de Edad"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/distribucion_edad.png"
)

plt.close()


# ==========================================
# FIGURA 4.4
# DISTRIBUCIÓN DEL IMPACTO TOTAL
# ==========================================

plt.figure()

sns.histplot(
    df["impacto_total"],
    bins=20,
    kde=True
)

plt.title(
    "Distribución del Impacto Total"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/distribucion_impacto_total.png"
)

plt.close()


# ==========================================
# FIGURA 4.5
# EVENTOS CRÍTICOS
# ==========================================

plt.figure()

sns.histplot(
    df["n_eventos_criticos"],
    bins=15
)

plt.title(
    "Distribución de Eventos Críticos"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/distribucion_eventos_criticos.png"
)

plt.close()


# ==========================================
# FIGURA 4.6
# SEGUIMIENTOS
# ==========================================

plt.figure()

sns.histplot(
    df["n_seguimientos"],
    bins=20,
    kde=True
)

plt.title(
    "Distribución del Número de Seguimientos"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/distribucion_seguimientos.png"
)

plt.close()


# ==========================================
# FIGURA 4.7
# FRECUENCIA DE AYUDAS
# ==========================================

plt.figure()

sns.histplot(
    df["frecuencia_ayudas"],
    bins=20,
    kde=True
)

plt.title(
    "Distribución de la Frecuencia de Ayudas"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/distribucion_frecuencia_ayudas.png"
)

plt.close()


# ==========================================
# FIGURA 4.8
# DISTRIBUCIÓN POR SEXO
# ==========================================

plt.figure()

ax = sns.countplot(
    data=df,
    x="sexo"
)

for p in ax.patches:

    ax.annotate(
        f"{p.get_height()}",
        (
            p.get_x() + p.get_width()/2,
            p.get_height()
        ),
        ha="center"
    )

plt.title(
    "Distribución por Sexo"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/distribucion_sexo.png"
)

plt.close()


# ==========================================
# FIGURA 4.9
# DISTRIBUCIÓN POR DIAGNÓSTICO
# ==========================================

plt.figure(
    figsize=(12,5)
)

ax = sns.countplot(
    data=df,
    x="diagnostico"
)

plt.xticks(
    rotation=45
)

plt.title(
    "Distribución por Diagnóstico"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/distribucion_diagnostico.png"
)

plt.close()


# ==========================================
# PIE CHART PRIORIDAD
# ==========================================

plt.figure()

df["nivel_prioridad"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")

plt.title(
    "Distribución Porcentual del Nivel de Prioridad"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/pie_prioridad.png"
)

plt.close()


# ==========================================
# PIE CHART SEXO
# ==========================================

plt.figure()

df["sexo"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.ylabel("")

plt.title(
    "Distribución Porcentual por Sexo"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/pie_sexo.png"
)

plt.close()

print()
print("="*60)
print("PARTE 2 COMPLETADA")
print("="*60)
print()
print("Figuras guardadas en reports/figures")



# ==========================================
# PARTE 3
# BOXPLOTS Y ANÁLISIS POR PRIORIDAD
# ==========================================

# ==========================================
# FIGURA 4.10
# IMPACTO TOTAL VS PRIORIDAD
# ==========================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="nivel_prioridad",
    y="impacto_total"
)

plt.title(
    "Impacto Total según Nivel de Prioridad"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/impacto_vs_prioridad.png"
)

plt.close()


# ==========================================
# FIGURA 4.11
# EVENTOS CRÍTICOS VS PRIORIDAD
# ==========================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="nivel_prioridad",
    y="n_eventos_criticos"
)

plt.title(
    "Eventos Críticos según Nivel de Prioridad"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/eventos_vs_prioridad.png"
)

plt.close()


# ==========================================
# FIGURA 4.12
# SEGUIMIENTOS VS PRIORIDAD
# ==========================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="nivel_prioridad",
    y="n_seguimientos"
)

plt.title(
    "Número de Seguimientos según Nivel de Prioridad"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/seguimientos_vs_prioridad.png"
)

plt.close()


# ==========================================
# FIGURA 4.13
# AFECTACIÓN PROMEDIO VS PRIORIDAD
# ==========================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="nivel_prioridad",
    y="nivel_afectacion_promedio"
)

plt.title(
    "Nivel de Afectación Promedio según Prioridad"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/afectacion_vs_prioridad.png"
)

plt.close()


# ==========================================
# FIGURA 4.14
# FRECUENCIA DE AYUDAS VS PRIORIDAD
# ==========================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="nivel_prioridad",
    y="frecuencia_ayudas"
)

plt.title(
    "Frecuencia de Ayudas según Nivel de Prioridad"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/frecuencia_ayudas_vs_prioridad.png"
)

plt.close()


# ==========================================
# FIGURA 4.15
# TRABAJO SOCIAL VS PRIORIDAD
# ==========================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="nivel_prioridad",
    y="n_trabajo_social"
)

plt.title(
    "Intervenciones de Trabajo Social según Prioridad"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/trabajo_social_vs_prioridad.png"
)

plt.close()


# ==========================================
# FIGURA 4.16
# PSICOLOGÍA VS PRIORIDAD
# ==========================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="nivel_prioridad",
    y="n_psicologia"
)

plt.title(
    "Intervenciones Psicológicas según Prioridad"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/psicologia_vs_prioridad.png"
)

plt.close()


# ==========================================
# FIGURA 4.17
# MERCADOS VS PRIORIDAD
# ==========================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    data=df,
    x="nivel_prioridad",
    y="n_mercados"
)

plt.title(
    "Mercados Entregados según Prioridad"
)

plt.tight_layout()

plt.savefig(
    "reports/figures/mercados_vs_prioridad.png"
)

plt.close()


print()
print("=" * 60)
print("PARTE 3 COMPLETADA")
print("=" * 60)
print()
print("Boxplots generados correctamente")
 


