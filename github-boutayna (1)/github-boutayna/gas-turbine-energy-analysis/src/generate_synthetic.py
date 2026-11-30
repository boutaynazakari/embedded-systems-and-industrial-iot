"""Génère un jeu de données SYNTHÉTIQUE représentatif d'une centrale à turbines à gaz (3 x 100 MW).

Aucune donnée réelle : les ordres de grandeur sont calibrés pour l'exemple
(production annuelle totale ~ 219 583 MWh, 3 groupes x 365 jours = 1 095 mesures journalières).
Consommation des auxiliaires = consommation de veille + part proportionnelle à la production
+ effet de la température (refroidissement) + bruit.
"""
import argparse
import numpy as np
import pandas as pd

TARGET_ANNUAL_MWH = 219_583
N_UNITS = 3
RATED_MW = 100


def generate(seed=42, start="2025-06-01", days=365):
    rng = np.random.default_rng(seed)
    dates = pd.date_range(start, periods=days, freq="D")
    doy = dates.dayofyear.values
    # température : saisonnalité + bruit
    temp = 20 + 8 * np.sin(2 * np.pi * (doy - 110) / 365) + rng.normal(0, 2, days)
    # demande réseau : plus forte l'été et en semaine
    season = 1 + 0.5 * np.clip((temp - 20) / 8, -1, 1)
    weekday = np.where(dates.dayofweek < 5, 1.0, 0.7)

    rows = []
    for unit in range(1, N_UNITS + 1):
        dispatch = np.clip(rng.beta(2, 5, days) * 2.2 * season * weekday, 0, 1)
        outage = rng.random(days) < 0.05                    # arrêts fortuits / maintenance
        dispatch[outage] = 0
        prod = dispatch * RATED_MW * 24 * rng.uniform(0.9, 1.0, days)       # MWh/jour
        for d in range(days):
            rows.append((dates[d], unit, prod[d], temp[d]))
    df = pd.DataFrame(rows, columns=["date", "unit", "production_mwh", "temp_c"])

    # calage de l'échelle sur la production annuelle cible
    df["production_mwh"] *= TARGET_ANNUAL_MWH / df["production_mwh"].sum()

    running = df["production_mwh"] > 1.0
    standby = np.where(running, 0.0, 1.2)                                   # MWh/j en veille
    aux = (standby + 0.018 * df["production_mwh"] + 0.02 * np.clip(df["temp_c"] - 20, 0, None) * running
           + rng.normal(0, 0.15, len(df)) + 0.8 * running)
    df["auxiliaires_mwh"] = aux.clip(lower=0.2).round(3)
    df["production_mwh"] = df["production_mwh"].round(3)
    df["temp_c"] = df["temp_c"].round(1)
    return df


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data/synthetic_plant_data.csv")
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    df = generate(a.seed)
    df.to_csv(a.out, index=False)
    print(f"{len(df)} lignes -> {a.out} | production totale {df.production_mwh.sum():,.0f} MWh")
