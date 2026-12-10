import os

import pandas as pd

COLUMNAS = [
    "sexo",
    "tipo_de_emprendimiento",
    "idea_negocio",
    "barrio",
    "estrato",
    "comuna_ciudadano",
    "fecha_de_beneficio",
    "monto_del_credito",
    "línea_credito",
]
COLUMNAS_TEXTO = [
    "sexo",
    "tipo_de_emprendimiento",
    "idea_negocio",
    "barrio",
    "línea_credito",
]


def limpiar_texto(serie):
    return (
        serie.str.lower()
        .str.replace("_", " ", regex=False)
        .str.replace("-", " ", regex=False)
        .str.split()
        .str.join(" ")
    )


def limpiar_fecha(serie):
    fechas = pd.to_datetime(serie, format="%d/%m/%Y", errors="coerce")
    fechas = fechas.fillna(pd.to_datetime(serie, format="%Y/%m/%d", errors="coerce"))
    return fechas.dt.strftime("%Y-%m-%d")


def limpiar_monto(serie):
    return (
        serie.str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
        .astype(float)
        .astype(int)
    )


def pregunta_01():
    """
    (deja aquí el docstring original)
    """
    # 1. Leer y quitar la columna de índice
    df = pd.read_csv("data/solicitudes_de_credito.csv.gz", sep=";", index_col=0)
    df = df[COLUMNAS].copy()

    # 2. Normalizar cada tipo de columna
    for columna in COLUMNAS_TEXTO:
        df[columna] = limpiar_texto(df[columna])

    df["estrato"] = df["estrato"].astype(int)
    df["fecha_de_beneficio"] = limpiar_fecha(df["fecha_de_beneficio"])
    df["monto_del_credito"] = limpiar_monto(df["monto_del_credito"])
    df["comuna_ciudadano"] = df["comuna_ciudadano"].astype("Int64")

    # 3. Quitar incompletos (excepto comuna) y duplicados
    columnas_obligatorias = [c for c in COLUMNAS if c != "comuna_ciudadano"]
    df = df.dropna(subset=columnas_obligatorias)
    df = df.drop_duplicates()

    # 4. Guardar
    os.makedirs("submission", exist_ok=True)
    df.to_csv("submission/solicitudes_de_credito.csv", sep=";", index=False)