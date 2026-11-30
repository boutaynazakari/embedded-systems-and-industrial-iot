"""Indicateurs de fiabilité : Pareto, MTBF, MTTR, disponibilité."""
import numpy as np
import pandas as pd


def failures(df):
    return df[df.event_type == "défaillance"].copy()


def summary(df, observation_hours):
    """MTBF, MTTR, disponibilité globale. MTBF = temps de bon fonctionnement / nb de défaillances."""
    f = failures(df)
    n, down = len(f), f.downtime_h.sum()
    up = observation_hours - down
    return {"défaillances": n, "arrêt cumulé (h)": down, "MTTR (h)": down / n,
            "MTBF (h)": up / n, "disponibilité (%)": up / observation_hours * 100}


def by_equipment(df, observation_hours):
    f = failures(df)
    g = f.groupby("equipment").agg(defaillances=("downtime_h", "size"), arret_h=("downtime_h", "sum"))
    g["MTTR_h"] = g.arret_h / g.defaillances
    g["MTBF_h"] = (observation_hours - g.arret_h) / g.defaillances
    g = g.sort_values("arret_h", ascending=False)
    g["cumul_%"] = g.arret_h.cumsum() / g.arret_h.sum() * 100
    return g


def pareto_classes(g, threshold=80):
    """Équipements qui représentent `threshold` % des heures d'arrêt (règle 80/20)."""
    n = int((g["cumul_%"] < threshold).sum()) + 1
    return list(g.index[:n])
