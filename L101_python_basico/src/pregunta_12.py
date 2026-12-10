import gzip


def pregunta_12():
    """
    Para cada letra de la primera columna (`letter`), sume todos los valores
    numéricos de los pares `clave:valor` de la quinta columna (`metrics`).
    Retorne un diccionario `{letra: suma}` con las letras en orden alfabético.
    """
    sumas = {}
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if not linea:
                continue
            columnas = linea.split("\t")
            letra = columnas[0]
            total_fila = 0
            for par in columnas[4].split(","):
                total_fila += int(par.split(":")[1])
            sumas[letra] = sumas.get(letra, 0) + total_fila
    return dict(sorted(sumas.items()))