# Système de gestion de batterie (BMS) Li-ion — ESP8266

Surveillance d'une batterie Li-ion (**tension, courant, température**) avec **protections MOSFET** contre les surtensions, surintensités et surchauffes.

## Fonctionnalités
- Mesure de la tension, du courant et de la température
- Coupure par MOSFET en cas de surtension, surintensité ou surchauffe
- Remontée des mesures (série / Wi-Fi)

## Seuils de protection (à valider selon votre cellule)
| Grandeur | Seuil |
|---|---|
| Tension max | `V_MAX` (voir fiche technique de la cellule) |
| Courant max | `I_MAX` |
| Température max | `T_MAX` |

## Structure
```
src/main.cpp   firmware
docs/          schéma électrique, mesures
```

## À compléter
- [ ] Schéma électrique et liste de matériel
- [ ] Seuils réels et résultats de tests de protection
- [ ] Photos du prototype

> ⚠️ Les batteries Li-ion présentent des risques (incendie). Ce projet est académique ; ne pas l'utiliser en production sans validation.

## Auteure
Boutayna ZAKARI — ENSAM Casablanca
