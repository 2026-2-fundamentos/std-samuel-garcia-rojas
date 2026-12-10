import pandas as pd


def pregunta_01():
    """
    ¿Cuántos registros tiene la tabla `data/tbl0.tsv`? Retorne la cantidad
    como un número entero.
    """
    tbl0 = pd.read_csv("data/tbl0.tsv", sep="\t")
    return tbl0.shape[0]

