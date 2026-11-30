# Architecture IoT de supervision étudiée

```
Compteurs intelligents (Modbus RTU / RS485)
        │  bus RS485
        ▼
Passerelle RS485 <-> Ethernet (Modbus TCP)
        │  réseau local
        ▼
Serveur / SCADA : archivage, tableaux de bord, alarmes
        │
        ▼
Analyse Python (ce dépôt) : tendances, prévision, détection d'anomalies
```
À compléter : références des compteurs, cartographie des registres, fréquence d'acquisition (selon l'étude réalisée).
