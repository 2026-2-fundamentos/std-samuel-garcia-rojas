import os

import numpy as np
import pandas as pd

RANGOS = ["0%", "1%-5%", "6%-10%", "más de 10%"]


def leer_datos():
    df = pd.read_csv(
        "data/superstore_orders.csv.gz",
        sep=";",
        decimal=",",
        encoding="utf-8-sig",
    )
    df["is_loss"] = df["Profit"] < 0
    df["loss"] = np.where(df["is_loss"], -df["Profit"], 0)
    df["discount_band"] = pd.cut(
        df["Discount"],
        bins=[-np.inf, 0, 0.05, 0.10, np.inf],
        labels=RANGOS,
    ).astype(str)
    return df


def agregar(df, claves):
    tabla = df.groupby(claves, sort=False).agg(
        lines=("Sales", "size"),
        sales=("Sales", "sum"),
        profit=("Profit", "sum"),
        loss_line_rate=("is_loss", "mean"),
        lost_profit=("loss", "sum"),
    )
    tabla["profit_margin"] = tabla["profit"] / tabla["sales"]
    return tabla.reset_index()


def resumen_general(df):
    fila = {
        "lines": len(df),
        "orders": df["Order ID"].nunique(),
        "sales": df["Sales"].sum(),
        "profit": df["Profit"].sum(),
        "profit_margin": df["Profit"].sum() / df["Sales"].sum(),
        "loss_lines": int(df["is_loss"].sum()),
        "loss_line_rate": df["is_loss"].mean(),
        "lost_profit": df["loss"].sum(),
    }
    return pd.DataFrame([fila])


def resumen_descuentos(df):
    tabla = agregar(df, "discount_band")
    tabla["discount_band"] = pd.Categorical(
        tabla["discount_band"], categories=RANGOS, ordered=True
    )
    tabla = tabla.sort_values("discount_band")
    tabla["discount_band"] = tabla["discount_band"].astype(str)
    columnas = [
        "discount_band",
        "lines",
        "sales",
        "profit",
        "profit_margin",
        "loss_line_rate",
        "lost_profit",
    ]
    return tabla[columnas].reset_index(drop=True)


def segmentos_prioritarios(df):
    claves = ["Customer Segment", "Product Category"]
    tabla = agregar(df, claves)
    tabla = tabla[tabla["lines"] >= 100]
    tabla = tabla.sort_values("lost_profit", ascending=False).head(5)
    columnas = claves + ["lines", "sales", "profit", "profit_margin", "lost_profit"]
    return tabla[columnas].reset_index(drop=True)


def pregunta_01():
    """
    (deja aquí el docstring original)
    """
    df = leer_datos()

    resumen = resumen_general(df)
    descuentos = resumen_descuentos(df)
    segmentos = segmentos_prioritarios(df)

    os.makedirs("submission", exist_ok=True)
    resumen.to_csv("submission/profitability_summary.csv", index=False)
    descuentos.to_csv("submission/discount_summary.csv", index=False)
    segmentos.to_csv("submission/priority_segments.csv", index=False)

    return resumen, descuentos, segmentos