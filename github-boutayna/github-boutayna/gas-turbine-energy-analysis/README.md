# Analyse et prévision de la consommation des auxiliaires — centrale à turbines à gaz

Méthodologie Python d'analyse de **12 mois de données de production et de consommation** (plus de 1 000 mesures) pour identifier les tendances et prévoir la consommation des auxiliaires. Réalisée lors d'un stage à l'ONEE (centrale 3 × 100 MW, Mohammedia, 2026).

> 🔒 **Confidentialité** : aucune donnée réelle de l'ONEE n'est publiée. Le dépôt contient uniquement le code et un format de données attendu. Obtenir l'accord de votre maître de stage avant de publier quoi que ce soit.

## Contenu
- `src/analysis.py` : chargement, nettoyage, tendances mensuelles, prévision (Random Forest)
- `data/README.md` : format attendu des données
- `notebooks/` : exploration (à ajouter, sur données synthétiques)

## Utilisation
```bash
pip install -r requirements.txt
python src/analysis.py data/sample.csv
```

## Contexte complémentaire (étude du stage)
- Architecture IoT de supervision : compteurs intelligents + passerelle RS485/Ethernet
- Dimensionnement et simulation MATLAB/Simulink d'une installation PV (609,7 kWc ; 955 MWh/an)

## Auteure
Boutayna ZAKARI — ENSAM Casablanca
