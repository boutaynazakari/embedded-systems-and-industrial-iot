# Données

Organisation attendue (images en niveaux de gris ou couleur, redimensionnées automatiquement en 96x96) :
```
data/
  train/alert   train/drowsy
  val/alert     val/drowsy
  test/alert    test/drowsy
```
Le projet a été entraîné sur 4 000 images. **Les images ne sont pas publiées dans ce dépôt** : indiquez ici la source de votre jeu de données (et sa licence), par exemple un jeu public d'yeux ouverts/fermés ou de visages de conducteurs.

Pour tester la chaîne sans dataset : `python tools/make_synthetic_dataset.py` (images dessinées, aucune valeur de performance).
Découpez par **personne/séquence** (et non au hasard image par image) pour éviter les fuites entre train et test.
