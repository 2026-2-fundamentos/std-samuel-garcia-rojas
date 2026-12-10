import gzip


def pregunta_05():
    """
    Para cada letra de la primera columna (`letter`), encuentre el valor
    máximo y el valor mínimo de la segunda columna (`value`). Retorne una lista
    de tuplas `(letra, máximo, mínimo)` ordenada alfabéticamente por la letra.
    """
    valores_por_letra = {}
    with gzip.open("data/data.csv.gz", "rt", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if not linea:
                continue
            columnas = linea.split("\t")
            letra = columnas[0]
            valor = int(columnas[1])
            if letra not in valores_por_letra:
                valores_por_letra[letra] = []
            valores_por_letra[letra].append(valor)

    resultado = []
    for letra in sorted(valores_por_letra):
        valores = valores_por_letra[letra]
        resultado.append((letra, max(valores), min(valores)))
    return resultado