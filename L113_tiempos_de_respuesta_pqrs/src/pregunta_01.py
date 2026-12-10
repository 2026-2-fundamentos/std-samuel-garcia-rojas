import os

import numpy as np
import pandas as pd

PLAZO = 15
DIAS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def leer_canal(nombre_archivo, canal):
    df = pd.read_csv(f"data/historical_requests_{nombre_archivo}.csv.gz")
    df = df.drop_duplicates()
    df["channel"] = canal
    return df


def dias_habiles(entrada, salida):
    resultado = pd.Series(np.nan, index=entrada.index)
    respondidas = salida.notna()
    inicio = (entrada[respondidas] + pd.Timedelta(days=1)).values.astype("datetime64[D]")
    fin = (salida[respondidas] + pd.Timedelta(days=1)).values.astype("datetime64[D]")
    resultado[respondidas] = np.busday_count(inicio, fin)
    return resultado


def preparar_datos():
    df = pd.concat(
        [leer_canal("letter", "letter"), leer_canal("web", "web")],
        ignore_index=True,
    )
    df["in_date"] = pd.to_datetime(df["in_date"])
    df["out_date"] = pd.to_datetime(df["out_date"])

    df["answered"] = df["out_date"].notna()
    df["calendar_days"] = (df["out_date"] - df["in_date"]).dt.days
    df["business_days"] = dias_habiles(df["in_date"], df["out_date"])
    df["on_time"] = df["answered"] & (df["business_days"] <= PLAZO)
    df["year"] = df["in_date"].dt.year
    return df


def resumen_canales(df):
    tabla = df.groupby("channel", as_index=False).agg(
        requests=("channel", "size"),
        answered=("answered", "sum"),
        median_business_days=("business_days", "median"),
        on_time_rate=("on_time", "mean"),
    )
    tabla["pending"] = tabla["requests"] - tabla["answered"]
    columnas = [
        "channel",
        "requests",
        "answered",
        "pending",
        "median_business_days",
        "on_time_rate",
    ]
    return tabla.sort_values("channel")[columnas].reset_index(drop=True)


def resumen_anual(df):
    tabla = df.groupby(["year", "channel"], as_index=False).agg(
        requests=("channel", "size"),
        answered=("answered", "sum"),
        on_time_rate=("on_time", "mean"),
    )
    tabla["pending"] = tabla["requests"] - tabla["answered"]
    columnas = ["year", "channel", "requests", "pending", "on_time_rate"]
    return tabla.sort_values(["year", "channel"])[columnas].reset_index(drop=True)


def resumen_dia_entrada(df):
    tabla = df.groupby("day_name").agg(
        requests=("channel", "size"),
        median_calendar_days=("calendar_days", "median"),
        median_business_days=("business_days", "median"),
    )
    return tabla.reindex(DIAS).reset_index()


def pregunta_01():
    """
    (deja aquí el docstring original)
    """
    df = preparar_datos()

    canales = resumen_canales(df)
    anual = resumen_anual(df)
    dias = resumen_dia_entrada(df)

    os.makedirs("submission", exist_ok=True)
    canales.to_csv("submission/channel_summary.csv", index=False)
    anual.to_csv("submission/yearly_summary.csv", index=False)
    dias.to_csv("submission/entry_day_summary.csv", index=False)

    return canales, anual, dias