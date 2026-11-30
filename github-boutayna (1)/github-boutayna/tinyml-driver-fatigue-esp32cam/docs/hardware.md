# Matériel et mise en route

| Élément | Détail |
|---|---|
| Carte | ESP32-CAM AI-Thinker (OV2640, PSRAM 4 Mo) |
| Alerte sonore | Buzzer actif sur GPIO13 (via transistor si courant > 20 mA) |
| LED | LED rouge intégrée (GPIO33, active à LOW) |
| Programmation | Adaptateur USB-série FTDI 3,3 V ; relier GPIO0 à GND pendant le flash, puis le retirer |
| Alimentation | 5 V stable, ≥ 500 mA (les chutes de tension provoquent des resets lors de l'inférence) |

Fixation : caméra face au conducteur, à hauteur du tableau de bord ou du montant de pare-brise, éclairage proche infrarouge conseillé pour la conduite de nuit (non traité ici).

## Étapes
1. `python tools/make_synthetic_dataset.py` (test) **ou** placer votre jeu dans `data/`
2. `python training/train.py && python training/quantize.py && python training/evaluate.py`
3. `python tools/export_c_array.py models/fatigue_cnn_int8.tflite`
4. `cd firmware && pio run -t upload && pio device monitor`
5. Relever la taille de l'arena et la latence affichées au démarrage / par image, et les reporter dans le README.
