import pandas as pd


def unir_ordenado(textos):
    """Ordena los textos de un grupo y los une con ','."""
    return ",".join(sorted(textos))


def pregunta_12():
    """
    En `data/tbl2.tsv`, cada valor de la columna `c0` aparece en varias
    filas. Construya un DataFrame con una fila por cada valor de `c0`, en
    orden ascendente, y las columnas `c0` y `c5`. En `c5`, forme un texto
    `c5a:c5b` para cada fila de ese `c0`, ordene esos textos alfabéticamente y
    únalos separados por comas.
    """
    tbl2 = pd.read_csv("data/tbl2.tsv", sep="\t")
    tbl2["c5"] = tbl2["c5a"] + ":" + tbl2["c5b"].astype(str)
    resultado = tbl2.groupby("c0")["c5"].apply(unir_ordenado)
    return resultado.reset_index()