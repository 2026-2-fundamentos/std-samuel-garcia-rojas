import os

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd


def construir_tabla(df):
    df = df.copy()
    df["OrderDate"] = pd.to_datetime(df["OrderDate"])
    df["order_month"] = df["OrderDate"].dt.to_period("M")
    df["cohort"] = df.groupby("CustomerID")["order_month"].transform("min")
    df["period_index"] = (df["order_month"] - df["cohort"]).apply(lambda d: d.n)

    tabla = (
        df.groupby(["cohort", "period_index"])["CustomerID"]
        .nunique()
        .reset_index(name="active_customers")
    )
    tamanos = tabla.loc[tabla["period_index"] == 0, ["cohort", "active_customers"]]
    tamanos = tamanos.rename(columns={"active_customers": "cohort_size"})
    tabla = tabla.merge(tamanos, on="cohort")

    tabla["retention_rate"] = tabla["active_customers"] / tabla["cohort_size"]
    tabla["cohort_month"] = tabla["cohort"].astype(str)
    tabla = tabla.sort_values(["cohort_month", "period_index"]).reset_index(drop=True)
    return tabla[
        ["cohort_month", "period_index", "active_customers", "cohort_size", "retention_rate"]
    ]


def dibujar_mapa(tabla, ruta):
    matriz = tabla.pivot(index="cohort_month", columns="period_index", values="retention_rate")

    fig, ax = plt.subplots(figsize=(10, 6))
    imagen = ax.imshow(matriz.values, cmap="Blues", vmin=0, vmax=1, aspect="auto")

    for fila in range(matriz.shape[0]):
        for columna in range(matriz.shape[1]):
            valor = matriz.iat[fila, columna]
            if pd.notna(valor):
                color = "white" if valor > 0.6 else "black"
                ax.text(columna, fila, f"{valor:.0%}", ha="center", va="center", color=color)

    ax.set_xticks(range(matriz.shape[1]))
    ax.set_xticklabels(matriz.columns)
    ax.set_yticks(range(matriz.shape[0]))
    ax.set_yticklabels(matriz.index)
    ax.set_xlabel("Meses desde la primera compra")
    ax.set_ylabel("Cohorte (mes de la primera compra)")
    ax.set_title("Retención de clientes por cohorte")
    fig.colorbar(imagen, ax=ax, format=matplotlib.ticker.PercentFormatter(1.0))

    fig.tight_layout()
    fig.savefig(ruta, dpi=150)
    plt.close(fig)


def build_cohort_analysis():
    """
    (deja aquí el docstring original)
    """
    df = pd.read_csv("data/sales.csv.gz")
    tabla = construir_tabla(df)

    os.makedirs("submission", exist_ok=True)
    tabla.to_csv("submission/cohort_retention.csv", index=False)
    dibujar_mapa(tabla, "submission/cohort_retention_heatmap.png")

    return tabla