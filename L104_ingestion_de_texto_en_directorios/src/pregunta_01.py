import os

import pandas as pd


def construir_dataset(carpeta_division):
    """Recorre negative/, neutral/ y positive/ y arma un DataFrame."""
    filas = []
    for sentimiento in sorted(os.listdir(carpeta_division)):
        carpeta_sentimiento = os.path.join(carpeta_division, sentimiento)
        if not os.path.isdir(carpeta_sentimiento):
            continue
        for nombre in sorted(os.listdir(carpeta_sentimiento)):
            if not nombre.endswith(".txt"):
                continue
            ruta = os.path.join(carpeta_sentimiento, nombre)
            with open(ruta, encoding="utf-8") as archivo:
                frase = archivo.read().strip()
            filas.append({"phrase": frase, "target": sentimiento})
    return pd.DataFrame(filas, columns=["phrase", "target"])


def pregunta_01():
    """
    (deja aquí el docstring original)
    """
    os.makedirs("submission", exist_ok=True)
    for division in ["train", "test"]:
        df = construir_dataset(os.path.join("data", division))
        df.to_csv(os.path.join("submission", f"{division}_dataset.csv"), index=False)