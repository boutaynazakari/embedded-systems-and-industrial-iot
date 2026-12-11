# Analyse de fiabilité des équipements — laverie de phosphate

Méthode d'analyse de **fiabilité et de disponibilité** à partir d'un journal d'événements de maintenance : **Pareto** des heures d'arrêt, **MTBF**, **MTTR**, disponibilité, répartition par cause. Reconstitution de l'analyse réalisée en stage au Groupe OCP (Laverie de Daoui, Khouribga, 2025) sur **données synthétiques**.


![Pareto](docs/pareto.png)

## Indicateurs calculés
- **MTTR** = arrêt cumulé / nombre de défaillances
- **MTBF** = (durée d'observation − arrêt cumulé) / nombre de défaillances
- **Disponibilité** = (durée d'observation − arrêt cumulé) / durée d'observation
- **Pareto 80/20** : équipements responsables de 80 % des heures d'arrêt

Les valeurs de MTBF / disponibilité dépendent de la **durée d'observation** (`OBS_HOURS` dans `src/run_all.py`, 45 jours par défaut) : à régler selon la période réelle du journal.

## Utilisation
```bash
pip install -r requirements.txt
python src/run_all.py                       # utilise data/synthetic_events.csv (généré si absent)
python src/run_all.py data/mon_journal.csv  # colonnes : timestamp, equipment, event_type, cause, downtime_h
python -m unittest discover -s tests
```
Sorties : `docs/summary.md`, `docs/by_equipment.csv`, `docs/pareto.png`, `docs/causes.png`.



## Auteure
Boutayna ZAKARI — ENSAM Casablanca
