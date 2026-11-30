"""Pipeline complet : données -> nettoyage -> analyse exploratoire -> modèles -> figures et tableaux.
Usage :  python src/run_all.py [data/mon_fichier.csv]   (défaut : données synthétiques)
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from data import FEATURES, TARGET, build_features, clean, load
from generate_synthetic import generate
from modeling import compare, models, split_chronological

OUT = "docs"
os.makedirs(OUT, exist_ok=True)

path = sys.argv[1] if len(sys.argv) > 1 else "data/synthetic_plant_data.csv"
if not os.path.exists(path):
    os.makedirs("data", exist_ok=True)
    generate().to_csv(path, index=False)
    print("Données synthétiques générées :", path)

raw = load(path)
df = clean(raw)

# ---------- 1) Analyse exploratoire ----------
monthly = (df.set_index("date").groupby("unit").resample("MS")[["production_mwh", "auxiliaires_mwh"]].sum()
           .groupby(level="date").sum())
monthly["taux_auxiliaires_%"] = monthly.auxiliaires_mwh / monthly.production_mwh * 100
monthly.round(2).to_csv(f"{OUT}/monthly_summary.csv")

fig, ax = plt.subplots(1, 2, figsize=(12, 4))
x = np.arange(len(monthly))
ax[0].bar(x - 0.2, monthly.production_mwh / 1000, 0.4, label="Production (GWh)")
ax2 = ax[0].twinx()
ax2.bar(x + 0.2, monthly.auxiliaires_mwh, 0.4, color="tab:orange", label="Auxiliaires (MWh)")
ax[0].set_xticks(x); ax[0].set_xticklabels([d.strftime("%m/%y") for d in monthly.index], rotation=45)
ax[0].set_ylabel("Production (GWh)"); ax2.set_ylabel("Auxiliaires (MWh)")
ax[0].set_title("Tendances mensuelles")
run = df[df.production_mwh > 1]
ax[1].scatter(run.production_mwh, run.auxiliaires_mwh, s=6, alpha=.4)
ax[1].set_xlabel("Production journalière (MWh)"); ax[1].set_ylabel("Auxiliaires (MWh)")
ax[1].set_title("Auxiliaires vs production (groupes en marche)")
fig.tight_layout(); fig.savefig(f"{OUT}/eda.png", dpi=140); plt.close(fig)

# ---------- 2) Modèles ----------
feat = build_features(df)
train, test = split_chronological(feat)
table, preds = compare(train, test)
table.round(3).to_csv(f"{OUT}/model_comparison.csv")
with open(f"{OUT}/model_comparison.md", "w") as f:
    f.write(f"# Comparaison des modèles ({len(train)} jours d'entraînement, {len(test)} de test, découpage chronologique)\n\n")
    f.write(table.round(3).to_markdown() if hasattr(table, "to_markdown") else table.round(3).to_string())
    f.write("\n")
print(table.round(3).to_string())

best = table["MAE (MWh)"].idxmin()
rf = models()["Random Forest"].fit(train[FEATURES], train[TARGET])
imp = pd.Series(rf.feature_importances_, index=FEATURES).sort_values()

fig, ax = plt.subplots(1, 2, figsize=(13, 4.2))
u1 = test[test.unit == 1]
idx = u1.index
ax[0].plot(u1.date, u1[TARGET], label="mesuré", lw=1)
ax[0].plot(u1.date, pd.Series(preds["Random Forest"], index=test.index).loc[idx], label="Random Forest", lw=1)
ax[0].set_title("Prévision sur la période de test (groupe 1)"); ax[0].legend(); ax[0].tick_params(axis="x", rotation=30)
ax[0].set_ylabel("Auxiliaires (MWh/j)")
imp.plot.barh(ax=ax[1]); ax[1].set_title("Importance des variables (Random Forest)")
fig.tight_layout(); fig.savefig(f"{OUT}/forecast.png", dpi=140); plt.close(fig)
print(f"\nMeilleur modèle (MAE) : {best}")
