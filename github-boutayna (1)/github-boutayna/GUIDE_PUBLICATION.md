# Publier sur GitHub

## Option rapide (CLI)
```bash
gh auth login
./publish_all.sh <votre_pseudo_github>
```
Crée les 5 dépôts de projets + le dépôt de profil (nommé exactement comme votre pseudo) et remplace le pseudo dans les liens.

## Option manuelle
Pour chaque dossier :
```bash
cd esp32-dc-motor-pid
git init -b main && git add . && git commit -m "Initial commit"
git remote add origin https://github.com/<pseudo>/esp32-dc-motor-pid.git
git push -u origin main
```
Le contenu de `boutayna-zakari/README.md` va dans un dépôt public **nommé comme votre pseudo** : il s'affiche sur votre profil.

## Avant de publier — checklist
- [ ] Remplacer les figures **simulées** par vos **mesures réelles** (moteur, BMS, précision du CNN) quand vous les avez
- [ ] TinyML : indiquer la source et la licence du jeu de données ; ajouter matrice de confusion, latence et arena mesurées
- [ ] Ajouter photos / vidéos des montages dans `docs/`
- [ ] ONEE / OCP : aucune donnée ni document interne ; les dépôts ne contiennent que des données **synthétiques**. Demandez l'accord de vos encadrants avant de mentionner les chiffres de l'étude
- [ ] Ajouter une licence (ex. MIT) si vous voulez autoriser la réutilisation
- [ ] Épingler les 5 dépôts sur votre profil et mettre le lien dans le CV / LinkedIn
