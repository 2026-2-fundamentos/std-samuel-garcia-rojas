import pandas as pd


def pregunta_09():
    """
    Retorne la tabla `data/tbl0.tsv` completa con una columna adicional
    llamada `year`, al final, que contenga el año de la fecha de la columna
    `c3` como un texto de cuatro caracteres.
    """
    tbl0 = pd.read_csv("data/tbl0.tsv", sep="\t")
    tbl0["year"] = tbl0["c3"].str[:4]
    return tbl0