import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from generate_synthetic import generate
from reliability import by_equipment, failures, pareto_classes, summary

OBS_HOURS = 45 * 24          # période d'observation (à adapter)
path = sys.argv[1] if len(sys.argv) > 1 else "data/synthetic_events.csv"
if not os.path.exists(path):
    generate().to_csv(path, index=False)
df = pd.read_csv(path, parse_dates=["timestamp"])
os.makedirs("docs", exist_ok=True)

s = summary(df, OBS_HOURS)
g = by_equipment(df, OBS_HOURS)
g.round(3).to_csv("docs/by_equipment.csv")
top = pareto_classes(g)
with open("docs/summary.md", "w") as f:
    f.write("# Synthèse fiabilité (données synthétiques)\n\n| Indicateur | Valeur |\n|---|---|\n")
    for k, v in s.items():
        f.write(f"| {k} | {v:.2f} |\n")
    f.write(f"\nÉquipements à 80 % des heures d'arrêt : {', '.join(top)}\n")
print(pd.Series(s).round(2).to_string(), "\n", g.round(2).to_string(), "\nPareto 80 % :", top)

fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(g.index, g.arret_h, color="tab:blue"); ax.set_ylabel("Heures d'arrêt")
ax.tick_params(axis="x", rotation=30)
ax2 = ax.twinx(); ax2.plot(g.index, g["cumul_%"], "o-", color="tab:red"); ax2.set_ylim(0, 105)
ax2.axhline(80, ls="--", c="gray", lw=.8); ax2.set_ylabel("Cumul (%)")
ax.set_title("Pareto des heures d'arrêt par équipement")
fig.tight_layout(); fig.savefig("docs/pareto.png", dpi=140)

c = failures(df).groupby("cause").downtime_h.sum().sort_values()
fig, ax = plt.subplots(figsize=(7, 3.5)); c.plot.barh(ax=ax); ax.set_xlabel("Heures d'arrêt")
ax.set_title("Arrêts par cause"); fig.tight_layout(); fig.savefig("docs/causes.png", dpi=140)
