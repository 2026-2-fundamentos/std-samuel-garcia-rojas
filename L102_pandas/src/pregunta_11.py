import pandas as pd


def unir_ordenado(letras):
    """Ordena las letras de un grupo y las une con ','."""
    return ",".join(sorted(letras))


def pregunta_11():
    """
    En `data/tbl1.tsv`, cada valor de la columna `c0` aparece en varias
    filas, una por cada letra de la columna `c4`. Construya un DataFrame con
    una fila por cada valor de `c0`, en orden ascendente, y las columnas `c0`
    y `c4`. En `c4`, escriba las letras de ese `c0` ordenadas alfabéticamente
    y separadas por comas.
    """
    tbl1 = pd.read_csv("data/tbl1.tsv", sep="\t")
    resultado = tbl1.groupby("c0")["c4"].apply(unir_ordenado)
    return resultado.reset_index()