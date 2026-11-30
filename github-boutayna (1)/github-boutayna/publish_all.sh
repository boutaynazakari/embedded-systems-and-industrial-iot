#!/usr/bin/env bash
# Publie les 5 projets + le profil sur GitHub avec la CLI `gh` (https://cli.github.com), après `gh auth login`.
# Usage : ./publish_all.sh <votre_pseudo_github>
set -e
USER_GH="${1:?usage: ./publish_all.sh <pseudo_github>}"
cd "$(dirname "$0")"

for d in tinyml-driver-fatigue-esp32cam esp32-dc-motor-pid bms-li-ion-esp8266 gas-turbine-energy-analysis ocp-reliability-analysis boutayna-zakari; do
  name="$d"; [ "$d" = "boutayna-zakari" ] && name="$USER_GH"   # le dépôt de profil porte exactement votre pseudo
  grep -rl "github.com/boutayna-zakari/" "$d" 2>/dev/null | xargs -r sed -i "s#github.com/boutayna-zakari/#github.com/$USER_GH/#g"
  (cd "$d"
   [ -d .git ] || git init -q -b main
   git add . && git commit -q -m "Initial commit" || true
   gh repo create "$USER_GH/$name" --public --source=. --push || echo "Depot $name deja existant : git push manuel")
done
echo "Termine. Epinglez les depots sur votre profil GitHub."
