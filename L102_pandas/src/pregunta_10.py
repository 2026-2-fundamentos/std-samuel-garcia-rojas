import pandas as pd


def unir_ordenado(valores):
    """Ordena los valores de un grupo y los une con ':'."""
    ordenados = sorted(valores)
    return ":".join(str(v) for v in ordenados)


def pregunta_10():
    """
    Usando `data/tbl0.tsv`, construya para cada categoría de la columna `c1`
    un texto con todos sus valores de la columna `c2`, ordenados de menor a
    mayor y separados por `:`. Retorne un DataFrame cuyo índice son las
    categorías, en orden alfabético, con una única columna llamada `c2`.
    """
    tbl0 = pd.read_csv("data/tbl0.tsv", sep="\t")
    resultado = tbl0.groupby("c1")["c2"].apply(unir_ordenado)
    return resultado.to_frame()