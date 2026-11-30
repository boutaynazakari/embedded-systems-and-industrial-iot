"""Interface de supervision temps réel (courbes + enregistrement CSV).

Exemples :
    python supervisor.py --port COM3 --setpoint 800 --kp 0.25 --ki 2.0
    python supervisor.py --port /dev/ttyUSB0 --log essai.csv
    python supervisor.py --replay ../docs/sim_step_response.csv      # sans matériel
"""
import argparse
import collections
import csv
import time

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

WINDOW = 400  # échantillons affichés (400 x 20 ms = 8 s)


def parse_line(line):
    """'t_ms,consigne,vitesse,pwm' -> (t_s, sp, rpm, pwm) ou None."""
    if not line or line.startswith("#"):
        return None
    try:
        t, sp, rpm, pwm = (float(x) for x in line.strip().split(","))
        return t / 1000.0, sp, rpm, pwm
    except ValueError:
        return None


def replay_source(path):
    with open(path) as f:
        for row in csv.DictReader(f):
            yield float(row["t_s"]), float(row["setpoint_rpm"]), float(row["speed_rpm"]), float(row["pwm"])


def serial_source(port, baud, commands, log_path):
    import serial  # import local : inutile en mode replay
    ser = serial.Serial(port, baud, timeout=0.05)
    time.sleep(2)  # reset de l'ESP32 à l'ouverture du port
    for c in commands:
        ser.write((c + "\n").encode())
        time.sleep(0.05)
    log = open(log_path, "w", newline="") if log_path else None
    writer = csv.writer(log) if log else None
    if writer:
        writer.writerow(["t_s", "setpoint_rpm", "speed_rpm", "pwm"])
    try:
        while True:
            line = ser.readline().decode(errors="ignore")
            rec = parse_line(line)
            if rec:
                if writer:
                    writer.writerow(rec)
                yield rec
            else:
                yield None
    finally:
        ser.write(b"STOP\n")
        ser.close()
        if log:
            log.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--setpoint", type=float)
    ap.add_argument("--kp", type=float)
    ap.add_argument("--ki", type=float)
    ap.add_argument("--kd", type=float)
    ap.add_argument("--log")
    ap.add_argument("--replay")
    a = ap.parse_args()

    if a.replay:
        src = replay_source(a.replay)
    else:
        if not a.port:
            ap.error("--port est requis (ou utilisez --replay)")
        cmds = [f"{k.upper()} {v}" for k, v in (("kp", a.kp), ("ki", a.ki), ("kd", a.kd)) if v is not None]
        if a.setpoint is not None:
            cmds.append(f"SP {a.setpoint}")
        cmds.append("RUN")
        src = serial_source(a.port, a.baud, cmds, a.log)

    t, sp, rpm, pwm = (collections.deque(maxlen=WINDOW) for _ in range(4))
    fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(9, 6))
    l_sp, = ax1.plot([], [], "--", label="consigne")
    l_rpm, = ax1.plot([], [], label="vitesse")
    l_pwm, = ax2.plot([], [], color="tab:orange")
    ax1.set_ylabel("tr/min"); ax1.legend(); ax1.grid(alpha=.3)
    ax2.set_ylabel("PWM"); ax2.set_xlabel("temps (s)"); ax2.grid(alpha=.3)
    txt = ax1.text(0.01, 0.95, "", transform=ax1.transAxes, va="top")

    def update(_):
        for _ in range(10):  # lit plusieurs échantillons par rafraîchissement
            try:
                rec = next(src)
            except StopIteration:
                break
            if rec:
                for d, v in zip((t, sp, rpm, pwm), rec):
                    d.append(v)
        if t:
            l_sp.set_data(t, sp); l_rpm.set_data(t, rpm); l_pwm.set_data(t, pwm)
            ax1.set_xlim(t[0], max(t[-1], t[0] + 1))
            ax1.relim(); ax1.autoscale_view(scalex=False)
            ax2.relim(); ax2.autoscale_view(scalex=False)
            txt.set_text(f"vitesse {rpm[-1]:.0f} tr/min | erreur {sp[-1]-rpm[-1]:+.1f} | PWM {pwm[-1]:.0f}")
        return l_sp, l_rpm, l_pwm, txt

    anim = FuncAnimation(fig, update, interval=50, cache_frame_data=False)
    plt.show()
    return anim


if __name__ == "__main__":
    main()
