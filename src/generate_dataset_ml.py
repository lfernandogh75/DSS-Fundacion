# generate_dataset_ml.py

import pandas as pd


def generar_dataset_ml():

    print("=" * 60)
    print("GENERANDO DATASET DE MACHINE LEARNING")
    print("=" * 60)

    # =====================================================
    # CARGAR TABLAS
    # =====================================================

    beneficiarios = pd.read_csv(
        "data/csv/beneficiarios.csv"
    )

    seguimientos = pd.read_csv(
        "data/csv/seguimientos.csv"
    )

    necesidades = pd.read_csv(
        "data/csv/necesidades.csv"
    )

    intervenciones = pd.read_csv(
        "data/csv/intervenciones.csv"
    )

    ayudas = pd.read_csv(
        "data/csv/ayudas.csv"
    )

    eventos = pd.read_csv(
        "data/csv/eventos_criticos.csv"
    )

    priorizaciones = pd.read_csv(
        "data/csv/priorizaciones.csv"
    )

    print("Construyendo variables...")

    # =====================================================
    # SEGUIMIENTOS
    # =====================================================

    seguimientos_features = (

        seguimientos

        .groupby("id_beneficiario")

        .agg(

            n_seguimientos=("id_seguimiento", "count"),

            n_remisiones=("remision", "sum")

        )

        .reset_index()

    )

    # =====================================================
    # NECESIDADES
    # =====================================================

    necesidades_merge = necesidades.merge(

        seguimientos[
            ["id_seguimiento", "id_beneficiario"]
        ],

        on="id_seguimiento"

    )

    necesidades_features = (

        necesidades_merge

        .groupby("id_beneficiario")

        .agg(

            nivel_afectacion_promedio=(

                "nivel_afectacion",

                "mean"

            )

        )

        .reset_index()

    )

    # =====================================================
    # INTERVENCIONES
    # =====================================================

    intervenciones_merge = intervenciones.merge(

        seguimientos[
            ["id_seguimiento", "id_beneficiario"]
        ],

        on="id_seguimiento"

    )

    intervenciones_features = (

        intervenciones_merge

        .groupby("id_beneficiario")

        .agg(

            n_trabajo_social=("trabajo_social", "sum"),

            n_psicologia=("psicologia", "sum"),

            n_talleres=("taller", "sum"),

            n_orientacion_familiar=(

                "orientacion_familiar",

                "sum"

            )

        )

        .reset_index()

    )

    # =====================================================
    # AYUDAS
    # =====================================================

    ayudas_merge = ayudas.merge(

        seguimientos[
            ["id_seguimiento", "id_beneficiario"]
        ],

        on="id_seguimiento"

    )

    ayudas_features = (

        ayudas_merge

        .groupby("id_beneficiario")

        .agg(

            n_mercados=("mercado", "sum"),

            n_alimentos_nutricionales=(

                "alimentos_nutricionales",

                "sum"

            ),

            n_aseo=("aseo", "sum"),

            n_ropa=("ropa", "sum"),

            frecuencia_ayudas=(

                "id_ayuda",

                "count"

            )

        )

        .reset_index()

    )

    # =====================================================
    # EVENTOS CRÍTICOS
    # =====================================================

    eventos_features = (

        eventos

        .groupby("id_beneficiario")

        .agg(

            n_eventos_criticos=(

                "id_evento",

                "count"

            ),

            impacto_total=(

                "nivel_impacto",

                "sum"

            )

        )

        .reset_index()

    )

    # =====================================================
    # DATASET BASE
    # =====================================================

    dataset = beneficiarios.merge(

        seguimientos_features,

        on="id_beneficiario",

        how="left"

    )

    dataset = dataset.merge(

        necesidades_features,

        on="id_beneficiario",

        how="left"

    )

    dataset = dataset.merge(

        intervenciones_features,

        on="id_beneficiario",

        how="left"

    )

    dataset = dataset.merge(

        ayudas_features,

        on="id_beneficiario",

        how="left"

    )

    dataset = dataset.merge(

        eventos_features,

        on="id_beneficiario",

        how="left"

    )

    # =====================================================
    # SOLO AÑADIR LA CLASE OBJETIVO
    # =====================================================

    dataset = dataset.merge(

        priorizaciones[
            [

                "id_beneficiario",

                "nivel_prioridad"

            ]

        ],

        on="id_beneficiario",

        how="left"

    )

    # =====================================================
    # LIMPIAR NULOS
    # =====================================================

    dataset.fillna(0, inplace=True)

    # =====================================================
    # DATASET RAW
    # =====================================================

    dataset.to_csv(

        "data/csv/dataset_final_ml_raw.csv",

        index=False

    )

    # =====================================================
    # DATASET MODELO
    # =====================================================

    dataset_model = dataset.copy()

    columnas_eliminar = [

        "nombre",

        "cuidador_principal",

        "telefono",

        "fecha_registro"

    ]

    dataset_model.drop(

        columns=columnas_eliminar,

        inplace=True,

        errors="ignore"

    )

    dataset_model.to_csv(

        "data/csv/dataset_final_ml_model.csv",

        index=False

    )

    print()

    print("Dataset RAW:", dataset.shape)

    print("Dataset MODEL:", dataset_model.shape)

    print()

    print("Archivos generados correctamente")

    return dataset_model


if __name__ == "__main__":

    generar_dataset_ml()