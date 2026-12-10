import os

import pandas as pd

HORA = "scheduled_departure_hour"
AEROLINEA = "reporting_airline"
OPERADOS = "operated_flights"
DEMORADOS = "delayed_departure_15_flights"
MINIMO_VUELOS = 100_000


def tasas_por_hora(df):
    horas = df.groupby(HORA, as_index=False)[[OPERADOS, DEMORADOS]].sum()
    horas["delay_rate"] = horas[DEMORADOS] / horas[OPERADOS]
    return horas.sort_values(HORA).reset_index(drop=True)


def demoras_ajustadas(df, horas):
    por_hora = df.groupby([AEROLINEA, HORA], as_index=False)[[OPERADOS, DEMORADOS]].sum()
    por_hora = por_hora.merge(horas[[HORA, "delay_rate"]], on=HORA)
    por_hora["expected_delayed_flights"] = por_hora[OPERADOS] * por_hora["delay_rate"]

    aerolineas = por_hora.groupby(AEROLINEA, as_index=False)[
        [OPERADOS, DEMORADOS, "expected_delayed_flights"]
    ].sum()
    aerolineas = aerolineas[aerolineas[OPERADOS] >= MINIMO_VUELOS].copy()

    aerolineas["delay_rate"] = aerolineas[DEMORADOS] / aerolineas[OPERADOS]
    aerolineas["observed_to_expected_ratio"] = (
        aerolineas[DEMORADOS] / aerolineas["expected_delayed_flights"]
    )
    aerolineas["crude_rank"] = (
        aerolineas["delay_rate"].rank(ascending=False, method="min").astype(int)
    )
    aerolineas["adjusted_rank"] = (
        aerolineas["observed_to_expected_ratio"]
        .rank(ascending=False, method="min")
        .astype(int)
    )

    columnas = [
        AEROLINEA,
        OPERADOS,
        DEMORADOS,
        "delay_rate",
        "expected_delayed_flights",
        "observed_to_expected_ratio",
        "crude_rank",
        "adjusted_rank",
    ]
    return aerolineas.sort_values("adjusted_rank")[columnas].reset_index(drop=True)


def pregunta_01():
    """
    (deja aquí el docstring original)
    """
    df = pd.read_csv("data/flights_by_carrier_day_hour.csv.gz")

    horas = tasas_por_hora(df)
    aerolineas = demoras_ajustadas(df, horas)

    os.makedirs("submission", exist_ok=True)
    horas.to_csv("submission/hourly_delay_rates.csv", index=False)
    aerolineas.to_csv("submission/carrier_adjusted_delays.csv", index=False)

    return horas, aerolineas