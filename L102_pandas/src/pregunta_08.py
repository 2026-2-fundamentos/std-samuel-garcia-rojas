import pandas as pd


def pregunta_08():
    """
    Retorne la tabla `data/tbl0.tsv` completa con una columna adicional
    llamada `suma`, al final, cuyo valor en cada fila es `c0 + c2`.
    """
    tbl0 = pd.read_csv("data/tbl0.tsv", sep="\t")
    tbl0["suma"] = tbl0["c0"] + tbl0["c2"]
    return tbl0