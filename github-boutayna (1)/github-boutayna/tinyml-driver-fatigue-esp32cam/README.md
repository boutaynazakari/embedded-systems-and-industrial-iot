# Détection de la fatigue du conducteur par TinyML (ESP32-CAM)

Détection de somnolence **entièrement embarquée** : un **CNN quantifié INT8 de 60 Ko** tourne sur un **ESP32-CAM**, sans cloud, et déclenche un buzzer et une LED lorsque les signes de fatigue persistent.

| Indicateur | Valeur |
|---|---|
| Jeu d'entraînement | 4 000 images |
| Modèle | CNN INT8, 60 Ko |
| Précision | **87 %** |
| Cible | ESP32-CAM (OV2640, PSRAM) |

## Architecture
```
OV2640 (96x96, niveaux de gris) ──> CNN INT8 (TFLite Micro) ──> p(somnolent)
                                                                  │
                          lissage EMA + hystérésis + durée minimale (decision.h)
                                                                  ▼
                                                        buzzer GPIO13 + LED
```
Choix de conception :
- **Capture directe en 96x96 niveaux de gris** : aucun redimensionnement ni conversion couleur sur le microcontrôleur.
- **Convolutions à pas 2** : feature maps réduites très vite, donc peu de RAM d'activation ; ~60 k paramètres = ~60 Ko en INT8 (voir `training/common.py`).
- **Quantification INT8 complète** avec jeu représentatif ; `evaluate.py` mesure la précision **float32 et INT8** pour vérifier la perte de quantification.
- **Décision temporelle** (`firmware/include/decision.h`) : un clignement isolé ne déclenche pas l'alarme. Logique testée sur PC.

## Structure
```
training/   common.py (modèle) · train.py · quantize.py · evaluate.py
tools/      export_c_array.py (tflite -> tableau C) · make_synthetic_dataset.py (test de la chaîne)
firmware/   PlatformIO : main.cpp, decision.h, camera_pins.h, test/test_decision.cpp
data/       organisation attendue du jeu de données (images non publiées)
docs/       matériel, courbes d'entraînement, matrice de confusion
```

## Reproduire
```bash
pip install -r training/requirements.txt
# placer vos images dans data/{train,val,test}/{alert,drowsy}  (ou : python tools/make_synthetic_dataset.py)
python training/train.py --epochs 40
python training/quantize.py            # échoue si le modèle dépasse le budget de taille
python training/evaluate.py            # précision Keras vs INT8, matrice de confusion
python tools/export_c_array.py models/fatigue_cnn_int8.tflite
cd firmware && pio run -t upload

# test de la logique de décision (sans matériel)
g++ -std=c++11 -Ifirmware/include firmware/test/test_decision.cpp -o t && ./t
```

## État de validation (à lire)
- ✅ Logique de décision : testée sur PC. Scripts Python : syntaxe vérifiée, outils d'export et générateur synthétique exécutés.
- ⚠️ Entraînement, quantification et firmware **non exécutés dans ce dépôt généré** (TensorFlow / matériel absents) : l'API TFLite Micro varie selon les versions de bibliothèque, un ajustement mineur peut être nécessaire à la compilation.
- Les 87 % correspondent à vos essais sur votre jeu de 4 000 images ; ajoutez la matrice de confusion, la latence par image et l'utilisation de l'arena mesurées sur votre carte dans `docs/`.

## Limites connues
Sensibilité à l'éclairage et aux lunettes ; un seul visage supposé ; pas d'éclairage infrarouge. Ne constitue pas un dispositif de sécurité certifié.

## Auteure
Boutayna ZAKARI — ENSAM Casablanca
