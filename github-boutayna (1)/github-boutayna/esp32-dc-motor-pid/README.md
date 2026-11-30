# Commande embarquée d'un moteur à courant continu (ESP32)

Asservissement de vitesse d'un moteur CC par **régulateur PID** sur ESP32 : codeur incrémental décodé en quadrature (x4) par interruptions, commande **PWM** d'un pont en H, **supervision temps réel** sur PC.

![Réponse simulée](docs/step_response.png)

## Ce que contient le projet
| Dossier | Contenu |
|---|---|
| `firmware/` | Firmware ESP32 (PlatformIO) : décodage quadrature, PID avec anti-windup, interface de commande série, télémétrie |
| `firmware/test/` | Tests unitaires du PID, exécutables sur PC avec `g++` |
| `simulation/` | Modèle électromécanique du moteur + PID identique au firmware, génère courbes et indicateurs |
| `supervision/` | Interface Python (pyserial + matplotlib) : courbes live, réglage des gains, enregistrement CSV, mode replay |
| `docs/` | Câblage, méthode de réglage, résultats de simulation |

## Points techniques
- **Décodage en quadrature x4** par table d'états sur les deux voies (résolution x4, sens détecté)
- **Dérivée sur la mesure, filtrée** : pas de « kick » lors d'un changement de consigne
- **Anti-windup conditionnel** : l'intégrale n'augmente pas pendant la saturation
- **Filtre passe-bas** sur la vitesse mesurée
- **Protocole série** : `SP 800`, `KP 0.3`, `RUN`, `STOP`, … (télémétrie CSV `t_ms,consigne,vitesse,pwm`)

## Démarrage rapide
```bash
# 1. Tests et simulation (sans matériel)
g++ -std=c++11 -Ifirmware/include firmware/test/test_pid.cpp -o test_pid && ./test_pid
python simulation/motor_sim.py --kp 0.25 --ki 2.0
python supervision/supervisor.py --replay docs/sim_step_response.csv

# 2. Matériel
cd firmware && pio run -t upload
python supervision/supervisor.py --port COM3 --setpoint 800 --kp 0.25 --ki 2.0 --log essai.csv
```
Adapter `firmware/include/config.h` (broches, impulsions par tour) à votre moteur.

## Résultats de simulation
Voir [`docs/sim_results.md`](docs/sim_results.md) (modèle à paramètres typiques : à remplacer par ceux de votre moteur).

> Les courbes ci-dessus sont **simulées**. Ajoutez vos essais réels (`--log`) dans `docs/` pour les comparer.

## Auteure
Boutayna ZAKARI — ENSAM Casablanca
