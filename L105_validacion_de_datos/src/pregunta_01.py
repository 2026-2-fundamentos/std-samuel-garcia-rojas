import json
import os

import pandas as pd

COLUMNAS_REQUERIDAS = [
    "supplier_id",
    "supplier",
    "country",
    "city",
    "purchase_date",
    "amount",
    "discount",
    "weight",
    "units",
    "unit_price",
    "contact_email",
]
VALORES_FALTANTES = ["", "N/A"]
PATRON_EMAIL = r"[^@\s]+@[^@\s]+\.[^@\s]+"


def normalizar_encabezado(nombre):
    nombre = nombre.replace("\ufeff", "")
    nombre = nombre.strip().lower()
    return nombre.replace(" ", "_")


def main():
    """
    (deja aquí el docstring original)
    """
    # 1. Leer SIN modificar los valores
    df = pd.read_csv(
        "data/ventas.csv.gz",
        dtype=str,
        keep_default_na=False,
    )

    # 2. Normalizar solo los encabezados
    df.columns = [normalizar_encabezado(c) for c in df.columns]

    # 3. Faltantes por columna
    faltantes = {
        columna: int(df[columna].isin(VALORES_FALTANTES).sum())
        for columna in df.columns
    }

    # 4. Correos inválidos
    emails = df["contact_email"]
    emails_invalidos = ~emails.str.fullmatch(PATRON_EMAIL)

    # 5. Unidades inválidas
    unidades = pd.to_numeric(df["units"], errors="coerce")
    unidades = unidades.dropna()
    unidades_invalidas = (unidades <= 0) | (unidades % 1 != 0)

    # 6. Armar el reporte
    reporte = {
        "row_count": int(len(df)),
        "column_count": int(df.shape[1]),
        "missing_required_columns": sorted(set(COLUMNAS_REQUERIDAS) - set(df.columns)),
        "unexpected_columns": sorted(set(df.columns) - set(COLUMNAS_REQUERIDAS)),
        "duplicate_row_count": int(df.duplicated().sum()),
        "duplicate_supplier_id_row_count": int(
            df["supplier_id"].duplicated(keep=False).sum()
        ),
        "missing_value_count_by_column": faltantes,
        "invalid_email_count": int(emails_invalidos.sum()),
        "invalid_unit_count": int(unidades_invalidas.sum()),
        "country_values": sorted(df["country"].unique().tolist()),
    }

    # 7. Guardar el JSON
    os.makedirs("submission", exist_ok=True)
    with open("submission/data_quality_report.json", "w", encoding="utf-8") as archivo:
        json.dump(reporte, archivo, ensure_ascii=False, indent=2)

    return reporte