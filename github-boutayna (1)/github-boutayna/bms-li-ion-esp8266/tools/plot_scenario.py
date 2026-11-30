"""Trace le scénario de simulation (docs/scenario.csv) -> docs/scenario.png"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

d = pd.read_csv("docs/scenario.csv")
fig, ax = plt.subplots(5, 1, figsize=(9, 10), sharex=True)
ax[0].plot(d.t_s, d.v_cell); ax[0].axhline(4.25, ls="--", c="r", lw=.8); ax[0].axhline(2.8, ls="--", c="r", lw=.8); ax[0].set_ylabel("V cellule")
ax[1].plot(d.t_s, d.current_a, c="tab:green"); ax[1].set_ylabel("courant (A)")
ax[2].plot(d.t_s, d.temp_c, c="tab:orange"); ax[2].axhline(60, ls="--", c="r", lw=.8); ax[2].set_ylabel("T (°C)")
ax[3].plot(d.t_s, d.soc_pct, c="tab:purple"); ax[3].set_ylabel("SoC (%)")
ax[4].step(d.t_s, d.mosfet_on, where="post", c="k"); ax[4].set_ylabel("MOSFET (1=fermé)"); ax[4].set_xlabel("temps (s)")
for a in ax: a.grid(alpha=.3)
ax[0].set_title("Scénario simulé : surintensité (t=40 s), surchauffe (60-120 s), surtension chargeur (t=200 s)")
fig.tight_layout(); fig.savefig("docs/scenario.png", dpi=140)
