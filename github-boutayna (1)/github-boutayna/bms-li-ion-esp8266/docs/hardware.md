# Matériel et câblage

| Fonction | Composant | Liaison |
|---|---|---|
| Microcontrôleur | ESP8266 NodeMCU | |
| Tension + courant | INA219 + shunt 0,1 Ω (module courant) | I2C : SDA = D2, SCL = D1 |
| Température | NTC 10 kΩ (β = 3950) + résistance fixe 10 kΩ | A0 (montage : 3,3 V – 10 kΩ – A0 – NTC – GND) |
| Coupure | 2 MOSFET N en série tête-bêche (ou module BMS + MOSFET de puissance), côté négatif | D5 via driver de grille |
| Indicateur | LED intégrée | |

Remarques de sécurité et de conception
- Mesure de courant : l'INA219 sur ce montage couvre au plus ~3 A en `setCalibration_32V_2A` ; adapter shunt et calibration pour une autre plage.
- Les MOSFET doivent être de type *logic-level* (VGS(th) bas) ou pilotés par un driver, car l'ESP8266 sort 3,3 V.
- La coupure **n'est pas un remplaçant** d'une protection matérielle indépendante : prévoir un fusible et, pour tout usage réel, un circuit de protection dédié (DW01 / BQ29xx).
- Le firmware démarre MOSFET ouvert et reste coupé en cas de défaut de capteur (fail-safe).
- Calibrer le seuil de température sur le capteur réellement fixé contre la cellule.
