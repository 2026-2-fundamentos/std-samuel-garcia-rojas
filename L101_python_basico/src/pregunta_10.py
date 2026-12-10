import gzip


def pregunta_10():
    """
    Para cada registro del archivo, en el mismo orden en que aparecen,
    retorne una tupla con la letra de la primera columna (`letter`), la
    cantidad de elementos de la cuarta columna (`codes`) y la cantidad de
    pares de la quinta columna (`metrics`). El resultado es una lista con una
    tupla por registro.
    """
    resultado = []
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if not linea:
                continue
            columnas = linea.split("\t")
            letra = columnas[0]
            cantidad_codigos = len(columnas[3].split(","))
            cantidad_pares = len(columnas[4].split(","))
            resultado.append((letra, cantidad_codigos, cantidad_pares))
    return resultado