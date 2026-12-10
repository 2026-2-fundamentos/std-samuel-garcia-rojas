import glob
import os

import pandas as pd


def leer_archivos():
    rutas = sorted(glob.glob("data/bank-marketing-campaing-*.csv.gz"))
    partes = [pd.read_csv(ruta, index_col=0) for ruta in rutas]
    return pd.concat(partes, ignore_index=True)


def construir_client(df):
    client = df[
        ["client_id", "age", "job", "marital", "education", "credit_default", "mortgage"]
    ].copy()
    client["job"] = (
        client["job"].str.replace(".", "", regex=False).str.replace("-", "_", regex=False)
    )
    client["education"] = (
        client["education"].str.replace(".", "_", regex=False).replace("unknown", pd.NA)
    )
    client["credit_default"] = (client["credit_default"] == "yes").astype(int)
    client["mortgage"] = (client["mortgage"] == "yes").astype(int)
    return client


def construir_campaign(df):
    campaign = df[
        [
            "client_id",
            "number_contacts",
            "contact_duration",
            "previous_campaign_contacts",
            "previous_outcome",
            "campaign_outcome",
        ]
    ].copy()
    campaign["previous_outcome"] = (campaign["previous_outcome"] == "success").astype(int)
    campaign["campaign_outcome"] = (campaign["campaign_outcome"] == "yes").astype(int)

    texto_fecha = "2022-" + df["month"] + "-" + df["day"].astype(str)
    campaign["last_contact_date"] = pd.to_datetime(
        texto_fecha, format="%Y-%b-%d"
    ).dt.strftime("%Y-%m-%d")
    return campaign


def construir_economics(df):
    return df[["client_id", "cons_price_idx", "euribor_three_months"]].copy()


def clean_campaign_data():
    """
    (deja aquí el docstring original)
    """
    df = leer_archivos()

    client = construir_client(df)
    campaign = construir_campaign(df)
    economics = construir_economics(df)

    os.makedirs("submission", exist_ok=True)
    client.to_csv("submission/client.csv", index=False)
    campaign.to_csv("submission/campaign.csv", index=False)
    economics.to_csv("submission/economics.csv", index=False)

    return client, campaign, economics