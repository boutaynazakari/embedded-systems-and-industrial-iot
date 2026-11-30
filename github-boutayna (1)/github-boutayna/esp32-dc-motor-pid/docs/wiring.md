# Câblage

| Signal | ESP32 | Remarque |
|---|---|---|
| Codeur A | GPIO34 | GPIO34/35 sont en entrée seule et sans pull-up interne : ajouter 10 kΩ vers 3,3 V |
| Codeur B | GPIO35 | idem |
| PWM (ENA) | GPIO25 | 20 kHz, 8 bits |
| IN1 / IN2 | GPIO26 / GPIO27 | sens de rotation |
| GND | GND commun | **masse commune** ESP32 / pont en H / alimentation moteur |

- Alimenter le moteur par une alimentation séparée (pas par le 3,3 V ni le 5 V de l'ESP32).
- Alimenter le codeur en 3,3 V si ses sorties sont 3,3 V ; sinon adapter les niveaux (diviseur ou level-shifter).
- Ajouter une diode de roue libre si le pont en H n'en intègre pas, et un condensateur de découplage près du moteur.
- Pont en H compatible : L298N, TB6612FNG, DRV8871 (adapter IN1/IN2/PWM selon le composant).
