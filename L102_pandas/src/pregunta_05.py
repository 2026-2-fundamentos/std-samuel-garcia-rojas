import pandas as pd


def pregunta_05():
    """
    Usando `data/tbl0.tsv`, encuentre el valor máximo de la columna `c2` para
    cada categoría de la columna `c1`. Retorne una Serie de Pandas cuyo índice
    son las categorías, en orden alfabético, y cuyos valores son los máximos.
    """
    tbl0 = pd.read_csv("data/tbl0.tsv", sep="\t")
    return tbl0.groupby("c1")["c2"].max()