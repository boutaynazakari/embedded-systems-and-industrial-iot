# Comparaison des modèles (867 jours d'entraînement, 219 de test, découpage chronologique)

| Modèle            |   MAE (MWh) |   RMSE (MWh) |   MAPE (%) |   MAE validation croisée temporelle (MWh) |
|:------------------|------------:|-------------:|-----------:|------------------------------------------:|
| Persistance (J-1) |       2.575 |        3.111 |     78.445 |                                   nan     |
| Régression Ridge  |       0.121 |        0.149 |      3.493 |                                     0.128 |
| Random Forest     |       0.126 |        0.155 |      3.36  |                                     0.143 |
| Gradient Boosting |       0.123 |        0.153 |      3.346 |                                     0.146 |
