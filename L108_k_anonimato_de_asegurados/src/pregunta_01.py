import json
import os

import pandas as pd

K = 5
CUASI_IDENTIFICADORES_ORIGINALES = ["age", "sex", "bmi", "children", "region"]
ESQUEMAS = {
    "with_children": ["age_group", "sex", "bmi_group", "children_group", "region"],
    "without_children": ["age_group", "sex", "bmi_group", "region"],
}


def generalizar(df):
    df = df.copy()
    df["age_group"] = pd.cut(
        df["age"],
        bins=[18, 30, 40, 50, 65],
        labels=["18-29", "30-39", "40-49", "50-64"],
        right=False,
    ).astype(str)
    df["bmi_group"] = pd.cut(
        df["bmi"],
        bins=[0, 18.5, 25, 30, float("inf")],
        labels=["bajo peso", "normal", "sobrepeso", "obesidad"],
        right=False,
    ).astype(str)
    df["children_group"] = pd.cut(
        df["children"],
        bins=[0, 1, 3, float("inf")],
        labels=["0", "1-2", "3+"],
        right=False,
    ).astype(str)
    return df


def tamano_de_clase(df, columnas):
    return df.groupby(columnas)[columnas[0]].transform("size")


def evaluar_esquema(df, columnas):
    tamanos = tamano_de_clase(df, columnas)
    publicados = df[tamanos >= K]

    fumadores_por_clase = publicados.groupby(columnas)["smoker"].nunique()
    clases_sin_diversidad = fumadores_por_clase[fumadores_por_clase == 1]

    diversidad_por_registro = publicados.groupby(columnas)["smoker"].transform("nunique")
    registros_sin_diversidad = int((diversidad_por_registro == 1).sum())

    resumen = {
        "quasi_identifiers": columnas,
        "equivalence_classes": int(df.groupby(columnas).ngroups),
        "k_before_suppression": int(tamanos.min()),
        "suppressed_records": int((tamanos < K).sum()),
        "published_records": int(len(publicados)),
        "published_classes": int(publicados.groupby(columnas).ngroups),
        "classes_without_smoker_diversity": int(len(clases_sin_diversidad)),
        "records_without_smoker_diversity": registros_sin_diversidad,
    }
    return resumen, publicados


def pregunta_01():
    """
    (deja aquí el docstring original)
    """
    df = pd.read_csv("data/insurance.csv.gz")

    # 1. Riesgo con los datos originales
    tamanos_originales = tamano_de_clase(df, CUASI_IDENTIFICADORES_ORIGINALES)

    # 2. Generalizar y evaluar cada esquema
    generalizado = generalizar(df)
    resumenes = {}
    publicados_por_esquema = {}
    for nombre, columnas in ESQUEMAS.items():
        resumen, publicados = evaluar_esquema(generalizado, columnas)
        resumenes[nombre] = resumen
        publicados_por_esquema[nombre] = publicados

    # 3. Elegir el esquema que suprime menos
    seleccionado = min(resumenes, key=lambda n: resumenes[n]["suppressed_records"])
    publicados = publicados_por_esquema[seleccionado]

    # 4. Reporte
    reporte = {
        "original_k": int(tamanos_originales.min()),
        "original_unique_records": int((tamanos_originales == 1).sum()),
        "schemes": resumenes,
        "selected_scheme": seleccionado,
        "mean_charges_original": float(df["charges"].mean()),
        "mean_charges_published": float(publicados["charges"].mean()),
        "smoker_rate_original": float((df["smoker"] == "yes").mean()),
        "smoker_rate_published": float((publicados["smoker"] == "yes").mean()),
    }

    # 5. Guardar
    os.makedirs("submission", exist_ok=True)
    columnas_publicadas = ESQUEMAS[seleccionado] + ["smoker", "charges"]
    publicados[columnas_publicadas].to_csv(
        "submission/insurance_published.csv", index=False
    )
    with open("submission/privacy_report.json", "w", encoding="utf-8") as archivo:
        json.dump(reporte, archivo, ensure_ascii=False, indent=2)

    return reporte