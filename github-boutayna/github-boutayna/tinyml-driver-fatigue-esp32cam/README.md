# Détection de la fatigue du conducteur par TinyML (ESP32-CAM)

Système embarqué de détection de fatigue basé sur un **CNN quantifié INT8 (60 Ko)** exécuté directement sur un **ESP32-CAM**, sans connexion cloud.

## Résultats
| Indicateur | Valeur |
|---|---|
| Jeu d'entraînement | 4 000 images |
| Taille du modèle (INT8) | 60 Ko |
| Précision | 87 % |
| Plateforme cible | ESP32-CAM |

## Architecture
```
Caméra OV2640 -> Prétraitement (niveaux de gris, redim.) -> CNN INT8 (TFLite Micro) -> Décision -> Alerte
```

## Structure
```
training/   entraînement + quantification (Python / TensorFlow)
firmware/   code ESP32-CAM (TensorFlow Lite Micro)
models/     modèle .tflite et tableau C généré
docs/       schémas, courbes, photos du montage
```

## Utilisation
```bash
pip install -r training/requirements.txt
python training/train.py --data data/ --epochs 30
python training/quantize.py --model models/fatigue_cnn.keras --data data/
xxd -i models/fatigue_cnn_int8.tflite > firmware/src/model_data.cc
```
Puis ouvrir `firmware/` avec PlatformIO et flasher l'ESP32-CAM.

## À compléter
- [ ] Source du jeu de données (et licence) et classes utilisées
- [ ] Matrice de confusion, rappel/précision par classe
- [ ] Latence d'inférence et consommation mesurées
- [ ] Photos / vidéo de démonstration dans `docs/`

## Auteure
Boutayna ZAKARI — ENSAM Casablanca
