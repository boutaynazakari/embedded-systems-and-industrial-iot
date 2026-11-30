# Système de gestion de batterie (BMS) Li-ion — ESP8266

BMS à base d'ESP8266 : surveillance de la **tension, du courant et de la température** d'un pack Li-ion (1 à 4 cellules en série), **protection par MOSFET** contre les surtensions, sous-tensions, surintensités, surchauffes et charge à froid, estimation de l'**état de charge** et **serveur web JSON**.

![Scénario simulé](docs/scenario.png)

## Architecture
```
INA219 (V, I) ─┐
NTC sur A0  ───┼─> bms_logic.h : Protection + SocEstimator ─> MOSFET (D5) + LED
               │                                          └─> serveur web JSON
```
La logique est dans `firmware/include/bms_logic.h`, **sans dépendance Arduino** : elle est testée sur PC puis réutilisée telle quelle dans le firmware.

## Protections implémentées
| Défaut | Seuil par défaut | Rétablissement |
|---|---|---|
| Surtension | 4,25 V / cellule | < 4,15 V (hystérésis) |
| Sous-tension | 2,80 V / cellule | > 3,00 V |
| Surintensité décharge / charge | 3 A / 1,5 A | nouvel essai après 5 s, **verrouillage après 3 essais** |
| Surchauffe | 60 °C | < 50 °C |
| Charge à froid | < 0 °C (en charge uniquement) | > 5 °C |
| Capteur invalide | NaN / hors plage | coupure immédiate (fail-safe) |

Tous les seuils sont dans `Limits` (à adapter à la fiche technique de **votre** cellule). Un **filtrage anti-rebond** (3 échantillons consécutifs) évite les déclenchements sur un pic isolé.

## Estimation de l'état de charge
Initialisation par tension à vide (table OCV typique, à calibrer) puis **comptage coulomb**.

## Tests et simulation (sans matériel)
```bash
cd test
g++ -std=c++11 -I../firmware/include test_bms.cpp -o test_bms && ./test_bms      # série de tests unitaires
g++ -std=c++11 -I../firmware/include sim_scenario.cpp -o sim && ./sim > ../docs/scenario.csv
cd .. && python tools/plot_scenario.py                                            # -> docs/scenario.png
```
Le scénario simulé injecte une surintensité (t = 40 s), une surchauffe (60-120 s) et un défaut chargeur provoquant une surtension (t = 200 s) ; le graphe montre la coupure et la reprise du MOSFET.

## Utilisation sur matériel
```bash
cd firmware
cp include/secrets.h.example include/secrets.h     # renseigner le Wi-Fi
pio run -t upload && pio device monitor
curl http://<ip-de-l-esp>/                         # mesures en JSON
```
Câblage et précautions : [`docs/hardware.md`](docs/hardware.md).

> ⚠️ Projet académique. Les batteries Li-ion présentent un risque d'incendie : ne pas l'utiliser comme seule protection d'un pack réel sans protection matérielle indépendante et validation.

## Auteure
Boutayna ZAKARI — ENSAM Casablanca
