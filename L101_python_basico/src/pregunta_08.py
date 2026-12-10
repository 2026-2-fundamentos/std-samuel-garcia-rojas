import gzip


def pregunta_08():
    """
    Repita la pregunta 7, pero ahora cada lista de letras debe contener cada
    letra una sola vez y estar ordenada alfabéticamente. Retorne una lista de
    tuplas `(valor, letras)` ordenada por el valor.
    """
    letras_por_valor = {}
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if not linea:
                continue
            columnas = linea.split("\t")
            letra = columnas[0]
            valor = int(columnas[1])
            letras_por_valor.setdefault(valor, set()).add(letra)

    resultado = []
    for valor in sorted(letras_por_valor):
        letras = sorted(letras_por_valor[valor])
        resultado.append((valor, letras))
    return resultado