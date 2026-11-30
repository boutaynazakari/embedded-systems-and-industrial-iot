"""Chargement, nettoyage et construction des variables."""
import numpy as np
import pandas as pd

REQUIRED = ["date", "unit", "production_mwh", "auxiliaires_mwh", "temp_c"]


def load(path):
    df = pd.read_csv(path, parse_dates=["date"])
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Colonnes manquantes : {missing}")
    return df


def clean(df):
    """Supprime doublons, valeurs manquantes et valeurs physiquement impossibles."""
    n0 = len(df)
    df = df.drop_duplicates(subset=["date", "unit"]).dropna(subset=REQUIRED)
    df = df[(df.production_mwh >= 0) & (df.auxiliaires_mwh >= 0)]
    df = df[df.temp_c.between(-20, 60)]
    # valeurs aberrantes : résidu robuste (MAD) d'une droite auxiliaires = a * production + b,
    # ajustée séparément pour les groupes en marche et à l'arrêt
    keep = pd.Series(True, index=df.index)
    for running, sub in df.groupby(df.production_mwh > 1):
        if len(sub) < 20:
            continue
        if sub.production_mwh.std() < 1e-6:          # groupes à l'arrêt : production constante
            a_, b_ = 0.0, sub.auxiliaires_mwh.median()
        else:
            a_, b_ = np.polyfit(sub.production_mwh, sub.auxiliaires_mwh, 1)
        res = sub.auxiliaires_mwh - (a_ * sub.production_mwh + b_)
        mad = (res - res.median()).abs().median() * 1.4826
        keep[sub.index] = ((res - res.median()).abs() <= 6 * max(mad, 1e-6))
    df = df[keep]
    print(f"Nettoyage : {n0} -> {len(df)} lignes")
    return df.sort_values(["date", "unit"]).reset_index(drop=True)


def build_features(df):
    """Variables sans fuite d'information : les retards utilisent uniquement le passé."""
    df = df.sort_values(["unit", "date"]).copy()
    df["month"] = df.date.dt.month
    df["dow"] = df.date.dt.dayofweek
    df["is_running"] = (df.production_mwh > 1).astype(int)
    g = df.groupby("unit")
    df["aux_lag1"] = g.auxiliaires_mwh.shift(1)
    df["prod_lag1"] = g.production_mwh.shift(1)
    df["prod_roll7"] = g.production_mwh.transform(lambda s: s.shift(1).rolling(7, min_periods=3).mean())
    df = df.dropna().sort_values(["date", "unit"]).reset_index(drop=True)
    return df


FEATURES = ["production_mwh", "temp_c", "month", "dow", "is_running", "aux_lag1", "prod_lag1", "prod_roll7"]
TARGET = "auxiliaires_mwh"
