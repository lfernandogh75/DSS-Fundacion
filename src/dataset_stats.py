import pandas as pd

# Cargar dataset final mejorado
df = pd.read_csv("data/csv/dataset_final_ml_model.csv")

print("\n==============================")
print("DIMENSIONES DEL DATASET")
print("==============================")
print(df.shape)

print("\n==============================")
print("COLUMNAS")
print("==============================")
print(df.columns.tolist())

print("\n==============================")
print("TIPOS DE DATOS")
print("==============================")
print(df.info())

print("\n==============================")
print("DISTRIBUCIÓN DE CLASES")
print("==============================")

# Cambia el nombre si tu variable objetivo tiene otro nombre
print(df["nivel_prioridad"].value_counts())

print("\n==============================")
print("PORCENTAJE POR CLASE")
print("==============================")
print(
    round(
        df["nivel_prioridad"].value_counts(normalize=True) * 100,
        2
    )
)

print(df.shape)

print(df.info())

print(df.columns.tolist())