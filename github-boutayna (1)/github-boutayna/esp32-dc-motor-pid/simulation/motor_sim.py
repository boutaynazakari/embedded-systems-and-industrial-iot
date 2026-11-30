"""Simulation d'un moteur CC + régulateur PID (même algorithme que le firmware).

Modèle électromécanique :
    L di/dt = V - R i - Ke w
    J dw/dt = Kt i - b w - T_charge
Le PID est échantillonné à TS (20 ms) ; le moteur est intégré à 1 ms (Euler).
Les paramètres moteur sont des valeurs typiques : à remplacer par ceux du moteur réel.
"""
import argparse
import csv
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# --- Paramètres moteur (typiques, à identifier sur le banc réel) ---
R, L = 2.0, 5e-3          # ohm, H
KE = KT = 0.05            # V.s/rad, N.m/A
J, B = 2e-4, 1e-4         # kg.m², N.m.s/rad
VMAX = 12.0               # alimentation (V)
DT = 1e-3                 # pas d'intégration (s)
TS = 0.020                # période du PID (s)
PWM_MAX = 255


class PID:
    """Miroir Python de firmware/include/pid.h."""

    def __init__(self, kp, ki, kd, out_min=-PWM_MAX, out_max=PWM_MAX, d_alpha=0.2):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.out_min, self.out_max, self.d_alpha = out_min, out_max, d_alpha
        self.integral = 0.0
        self.prev_meas = None
        self.d_filt = 0.0

    def update(self, setpoint, meas, dt):
        err = setpoint - meas
        # dérivée sur la mesure (pas de "kick" sur changement de consigne), filtrée
        if self.prev_meas is None:
            self.prev_meas = meas
        d_raw = -(meas - self.prev_meas) / dt
        self.d_filt += self.d_alpha * (d_raw - self.d_filt)
        self.prev_meas = meas

        p = self.kp * err
        d = self.kd * self.d_filt
        i_candidate = self.integral + self.ki * err * dt
        u_unsat = p + i_candidate + d
        u = min(max(u_unsat, self.out_min), self.out_max)
        # anti-windup : on n'intègre que si la sortie n'est pas saturée
        # (ou si l'erreur ramène la sortie vers la zone linéaire)
        if u == u_unsat or (u_unsat > self.out_max and err < 0) or (u_unsat < self.out_min and err > 0):
            self.integral = i_candidate
        return u


def rpm_to_rads(rpm):
    return rpm * 2 * math.pi / 60


def rads_to_rpm(w):
    return w * 60 / (2 * math.pi)


def simulate(kp, ki, kd, setpoint_rpm=1000.0, t_end=4.0, load_time=2.5, load_torque=0.02):
    pid = PID(kp, ki, kd)
    i = w = 0.0
    u = 0.0
    log = []
    t = 0.0
    next_ctrl = 0.0
    while t < t_end:
        if t >= next_ctrl:
            u = pid.update(setpoint_rpm, rads_to_rpm(w), TS)
            next_ctrl += TS
        v = u / PWM_MAX * VMAX
        t_load = load_torque if t >= load_time else 0.0
        di = (v - R * i - KE * w) / L
        dw = (KT * i - B * w - t_load) / J
        i += di * DT
        w += dw * DT
        if abs(round(t / TS) * TS - t) < DT / 2:
            log.append((t, setpoint_rpm, rads_to_rpm(w), u))
        t += DT
    return log


def metrics(log, setpoint, t_load):
    ts = [r[0] for r in log]
    y = [r[2] for r in log]
    y_pre = [(t, v) for t, v in zip(ts, y) if t < t_load]
    peak = max(v for _, v in y_pre)
    overshoot = max(0.0, (peak - setpoint) / setpoint * 100)
    t10 = next(t for t, v in y_pre if v >= 0.1 * setpoint)
    t90 = next(t for t, v in y_pre if v >= 0.9 * setpoint)
    settle = 0.0
    for t, v in y_pre:
        if abs(v - setpoint) > 0.02 * setpoint:
            settle = t
    ss_err = abs(setpoint - y_pre[-1][1])
    # creux de vitesse après application de la charge
    y_post = [v for t, v in zip(ts, y) if t >= t_load]
    dip = setpoint - min(y_post)
    t_rec = 0.0
    for t, v in zip(ts, y):
        if t >= t_load and abs(v - setpoint) > 0.02 * setpoint:
            t_rec = t - t_load
    return dict(overshoot_pct=overshoot, rise_time_s=t90 - t10, settling_time_2pct_s=settle,
                steady_state_error_rpm=ss_err, load_dip_rpm=dip, load_recovery_s=t_rec)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--kp", type=float, default=0.25)
    ap.add_argument("--ki", type=float, default=2.0)
    ap.add_argument("--kd", type=float, default=0.0)
    ap.add_argument("--setpoint", type=float, default=1000.0)
    ap.add_argument("--out", default="docs")
    a = ap.parse_args()

    log = simulate(a.kp, a.ki, a.kd, a.setpoint)
    m = metrics(log, a.setpoint, 2.5)
    os.makedirs(a.out, exist_ok=True)
    with open(f"{a.out}/sim_step_response.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["t_s", "setpoint_rpm", "speed_rpm", "pwm"])
        w.writerows(log)

    t = [r[0] for r in log]
    fig, ax = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
    ax[0].plot(t, [r[1] for r in log], "--", label="consigne")
    ax[0].plot(t, [r[2] for r in log], label="vitesse")
    ax[0].axvline(2.5, color="gray", ls=":", label="perturbation de charge")
    ax[0].set_ylabel("vitesse (tr/min)")
    ax[0].legend()
    ax[0].grid(alpha=.3)
    ax[0].set_title(f"Simulation PID  Kp={a.kp} Ki={a.ki} Kd={a.kd}")
    ax[1].plot(t, [r[3] for r in log], color="tab:orange")
    ax[1].set_ylabel("commande PWM (-255..255)")
    ax[1].set_xlabel("temps (s)")
    ax[1].grid(alpha=.3)
    fig.tight_layout()
    fig.savefig(f"{a.out}/step_response.png", dpi=150)

    lines = ["# Résultats de simulation (modèle typique, pas des mesures)", "",
             f"Gains : Kp={a.kp}, Ki={a.ki}, Kd={a.kd} · consigne {a.setpoint:.0f} tr/min", "",
             "| Indicateur | Valeur |", "|---|---|"]
    names = {"overshoot_pct": "Dépassement (%)", "rise_time_s": "Temps de montée 10-90 % (s)",
             "settling_time_2pct_s": "Temps de réponse à 2 % (s)",
             "steady_state_error_rpm": "Erreur statique (tr/min)",
             "load_dip_rpm": "Creux de vitesse sur perturbation de charge (tr/min)",
             "load_recovery_s": "Temps de récupération à 2 % (s)"}
    for k, v in m.items():
        lines.append(f"| {names[k]} | {v:.3f} |")
    open(f"{a.out}/sim_results.md", "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))
