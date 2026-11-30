# Analyse et prévision de la consommation des auxiliaires — centrale à turbines à gaz

Pipeline Python d'analyse de données de production et de consommation d'une centrale à turbines à gaz (3 x 100 MW) : nettoyage, tendances mensuelles, **prévision de la consommation journalière des auxiliaires** et comparaison de modèles. Méthodologie développée lors d'un stage à l'ONEE (Mohammedia, 2026) puis reconstituée ici sur **données synthétiques**.

> 🔒 **Aucune donnée de l'ONEE n'est publiée.** Le jeu de données est généré (`src/generate_synthetic.py`) avec les mêmes ordres de grandeur (1 095 mesures, ~219 583 MWh/an). Brancher vos propres données au format décrit dans `data/README.md`.

![Tendances](docs/eda.png)
![Prévision](docs/forecast.png)

## Pipeline
```
CSV -> data.clean (doublons, valeurs impossibles, aberrants par résidu robuste MAD)
    -> data.build_features (retards J-1, moyenne glissante 7 j, calendrier, température ; sans fuite d'information)
    -> découpage chronologique train / test (80 / 20)
    -> modèles : persistance, Ridge, Random Forest, Gradient Boosting
    -> docs/ : tableau de comparaison, figures, synthèse mensuelle
```

## Résultats sur données synthétiques
| Modèle | MAE (MWh/j) | RMSE (MWh/j) | MAPE (%) |
|---|---|---|---|
| Persistance (J-1) | 2,575 | 3,111 | 78,4 |
| Régression Ridge | 0,121 | 0,149 | 3,49 |
| Random Forest | 0,126 | 0,155 | 3,36 |
| Gradient Boosting | 0,123 | 0,153 | 3,35 |

⚠️ **À interpréter avec prudence** : les données synthétiques sont générées par une relation presque linéaire, ce qui explique les très bonnes performances du modèle linéaire et l'écart modeste entre modèles. Ces chiffres valident le **pipeline**, pas la performance sur une vraie centrale ; sur données réelles, l'écart entre modèles sera différent et à mesurer avec la validation croisée temporelle fournie.

## Utilisation
```bash
pip install -r requirements.txt
python src/generate_synthetic.py            # (re)génère les données synthétiques
python src/run_all.py                       # pipeline complet -> docs/
python -m unittest discover -s tests        # tests
python src/pv_sizing.py                     # vérification rapide de l'étude photovoltaïque
```

## Volet photovoltaïque
`src/pv_sizing.py` reproduit l'ordre de grandeur de l'étude de dimensionnement (609,7 kWc -> ~955 MWh/an -> ~1,15 MDH/an) à partir de paramètres explicites (heures équivalentes plein soleil, performance ratio, valeur de l'énergie évitée) avec une analyse de sensibilité. Le dimensionnement détaillé de l'étude a été réalisé sous MATLAB/Simulink et n'est pas inclus ici.

## Contexte : architecture IoT de supervision étudiée
Compteurs intelligents -> passerelle RS485 / Ethernet -> supervision. Voir `docs/architecture.md`.

## Auteure
Boutayna ZAKARI — ENSAM Casablanca
