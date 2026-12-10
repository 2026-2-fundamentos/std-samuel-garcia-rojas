import re

import pandas as pd


def pregunta_01():
    """
    (deja aquí el docstring original)
    """
    with open("data/clusters_report.txt", encoding="utf-8") as archivo:
        lineas = archivo.readlines()

    # 1. Saltar las 4 líneas del encabezado
    lineas = lineas[4:]

    # 2. Recorrer línea por línea armando un registro por clúster
    registros = []
    for linea in lineas:
        if not linea.strip():
            continue

        coincidencia = re.match(r"^\s+(\d+)\s+(\d+)\s+([\d,]+)\s*%\s+(.*)$", linea)

        if coincidencia:
            # Línea que inicia un clúster nuevo
            cluster, cantidad, porcentaje, palabras = coincidencia.groups()
            registros.append(
                {
                    "cluster": int(cluster),
                    "cantidad_de_palabras_clave": int(cantidad),
                    "porcentaje_de_palabras_clave": float(porcentaje.replace(",", ".")),
                    "principales_palabras_clave": palabras,
                }
            )
        else:
            # Línea de continuación: se pega al último clúster
            registros[-1]["principales_palabras_clave"] += " " + linea.strip()

    # 3. Limpiar el texto de las palabras clave
    for registro in registros:
        texto = registro["principales_palabras_clave"]
        texto = " ".join(texto.split())
        texto = texto.rstrip(".")
        texto = re.sub(r"\s*,\s*", ", ", texto)
        registro["principales_palabras_clave"] = texto

    # 4. Construir el DataFrame
    return pd.DataFrame(registros)