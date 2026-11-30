# Données

`synthetic_plant_data.csv` est un jeu **synthétique** (généré par `src/generate_synthetic.py`) :
1 095 lignes = 3 groupes x 365 jours, production annuelle totale calée sur ~219 583 MWh.
**Ce ne sont pas des données de l'ONEE.**

## Format attendu pour vos propres données (CSV)
| colonne | description |
|---|---|
| `date` | AAAA-MM-JJ |
| `unit` | numéro du groupe (1, 2, 3) |
| `production_mwh` | énergie produite sur la journée |
| `auxiliaires_mwh` | énergie consommée par les auxiliaires |
| `temp_c` | température ambiante moyenne |

`python src/run_all.py data/mon_fichier.csv`
