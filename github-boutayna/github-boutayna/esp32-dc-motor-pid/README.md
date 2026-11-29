# Commande embarquée d'un moteur à courant continu (ESP32)

Asservissement de vitesse d'un moteur CC par **régulateur PID**, avec **codeur incrémental**, commande **PWM** et interface de supervision en temps réel.

## Fonctionnalités
- Lecture du codeur incrémental par interruptions
- Régulateur PID discret avec anti-windup
- Commande PWM d'un pont en H
- Essais fonctionnels et supervision série en temps réel

## Matériel
ESP32 · moteur CC avec codeur incrémental · pilote de moteur (pont en H) · alimentation adaptée

## Utilisation
1. Ouvrir le dossier avec PlatformIO
2. Adapter les broches et le nombre d'impulsions par tour dans `src/main.cpp`
3. Flasher, puis ouvrir le moniteur série (115200 bauds) pour voir consigne / mesure / commande

## Réglage
Méthode : Kp seul -> ajout de Ki -> ajout de Kd. Consigner les gains retenus et les courbes dans `docs/`.

## À compléter
- [ ] Schéma de câblage
- [ ] Courbes de réponse (échelon) et gains finaux
- [ ] Capture de l'interface de supervision

## Auteure
Boutayna ZAKARI — ENSAM Casablanca
