#pragma once
// ---- Brochage (à adapter à votre câblage, voir docs/wiring.md) ----
constexpr int PIN_ENC_A = 34;   // entrée seule, pull-up externe 10k conseillée
constexpr int PIN_ENC_B = 35;
constexpr int PIN_PWM   = 25;   // ENA du pont en H
constexpr int PIN_IN1   = 26;
constexpr int PIN_IN2   = 27;

// ---- Codeur : impulsions par tour moteur par voie x 4 (quadrature) ----
constexpr int COUNTS_PER_REV = 11 * 4 * 30;   // ex. 11 PPR, x4, réducteur 30:1 -> à adapter !

// ---- Échantillonnage et PWM ----
constexpr uint32_t TS_MS = 20;
constexpr int PWM_FREQ_HZ = 20000;
constexpr int PWM_RES_BITS = 8;
constexpr int PWM_MAX = 255;
constexpr float MAX_RPM = 3000;
constexpr float SPEED_FILTER_ALPHA = 0.4f;    // filtre passe-bas sur la vitesse mesurée

// ---- Gains de départ (issus de simulation/motor_sim.py : à re-régler sur le banc réel) ----
constexpr float KP_DEFAULT = 0.25f;
constexpr float KI_DEFAULT = 2.0f;
constexpr float KD_DEFAULT = 0.0f;
