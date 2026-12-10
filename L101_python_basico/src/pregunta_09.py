import gzip


def pregunta_09():
    """
    Cuente cuántas veces aparece cada clave en la quinta columna (`metrics`)
    de todo el archivo. Retorne un diccionario `{clave: cantidad}` con las
    claves en orden alfabético.
    """
    conteo = {}
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if not linea:
                continue
            columnas = linea.split("\t")
            for par in columnas[4].split(","):
                clave = par.split(":")[0]
                conteo[clave] = conteo.get(clave, 0) + 1
    return dict(sorted(conteo.items()))