"""Journal d'événements SYNTHÉTIQUE d'une laverie de phosphate (aucune donnée OCP).

Calibré sur les ordres de grandeur de l'étude : 314 enregistrements, 183 défaillances,
69,1 h d'arrêt cumulées. Les équipements et causes sont génériques.
"""
import numpy as np
import pandas as pd

N_RECORDS, N_FAILURES, TOTAL_DOWNTIME_H = 314, 183, 69.1
EQUIPMENT = {"Convoyeur à bande": 0.28, "Pompe de pulpe": 0.22, "Crible vibrant": 0.17,
             "Vanne motorisée": 0.13, "Hydrocyclone": 0.09, "Capteur de niveau": 0.07, "Broyeur": 0.04}
CAUSES = ["Mécanique", "Électrique", "Instrumentation", "Process (bourrage / colmatage)", "Automatisme"]


def generate(seed=7, start="2025-07-01", days=45):
    rng = np.random.default_rng(seed)
    t0 = pd.Timestamp(start)
    stamps = np.sort(rng.uniform(0, days * 24, N_RECORDS))
    eq = rng.choice(list(EQUIPMENT), N_RECORDS, p=list(EQUIPMENT.values()))
    is_fail = np.zeros(N_RECORDS, bool)
    is_fail[rng.choice(N_RECORDS, N_FAILURES, replace=False)] = True
    cause = rng.choice(CAUSES, N_RECORDS, p=[0.35, 0.2, 0.15, 0.2, 0.1])
    dur = rng.lognormal(mean=-1.0, sigma=0.9, size=N_RECORDS)          # heures
    dur = np.where(is_fail, dur, 0.0)
    dur *= TOTAL_DOWNTIME_H / dur.sum()                                # calage exact sur le cumul d'arrêts
    return pd.DataFrame({
        "timestamp": [t0 + pd.Timedelta(hours=float(h)) for h in stamps],
        "equipment": eq, "event_type": np.where(is_fail, "défaillance", "intervention préventive"),
        "cause": np.where(is_fail, cause, "—"), "downtime_h": dur.round(4)})


if __name__ == "__main__":
    df = generate()
    df.to_csv("data/synthetic_events.csv", index=False)
    f = df[df.event_type == "défaillance"]
    print(f"{len(df)} enregistrements, {len(f)} défaillances, {f.downtime_h.sum():.1f} h d'arrêt")
