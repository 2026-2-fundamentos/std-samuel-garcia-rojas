import pandas as pd


def pregunta_03():
    """
    Usando `data/tbl0.tsv`, cuente cuántos registros hay para cada categoría
    de la columna `c1`. Retorne una Serie de Pandas cuyo índice son las
    categorías, en orden alfabético, y cuyos valores son las cantidades.
    """
    tbl0 = pd.read_csv("data/tbl0.tsv", sep="\t")
    return tbl0["c1"].value_counts().sort_index()