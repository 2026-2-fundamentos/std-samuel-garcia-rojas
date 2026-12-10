import gzip


def pregunta_06():
    """
    La quinta columna (`metrics`) contiene pares `clave:valor` separados por
    comas. Para cada clave, encuentre el valor mínimo y el valor máximo que
    aparecen en todo el archivo. Retorne una lista de tuplas
    `(clave, mínimo, máximo)` ordenada alfabéticamente por la clave.
    """
    valores_por_clave = {}
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if not linea:
                continue
            columnas = linea.split("\t")
            metricas = columnas[4]
            for par in metricas.split(","):
                clave, valor = par.split(":")
                valores_por_clave.setdefault(clave, []).append(int(valor))

    resultado = []
    for clave in sorted(valores_por_clave):
        valores = valores_por_clave[clave]
        resultado.append((clave, min(valores), max(valores)))
    return resultado