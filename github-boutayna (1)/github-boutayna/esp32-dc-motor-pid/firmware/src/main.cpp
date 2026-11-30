// Asservissement de vitesse d'un moteur CC avec codeur incrémental - ESP32 (Arduino core 3.x)
//
// Commandes série (115200 bauds, terminées par \n) :
//   SP <rpm>   consigne en tr/min (signée)      RUN / STOP   activer / couper la commande
//   KP <x> KI <x> KD <x>   gains                 GAINS         afficher les gains
//   TEL ON|OFF  télémétrie CSV                   HELP
// Télémétrie : t_ms,consigne_rpm,vitesse_rpm,pwm
#include <Arduino.h>
#include "pid.h"
#include "config.h"

// --- Décodage en quadrature x4 (interruptions sur A et B) ---
volatile long g_ticks = 0;
volatile uint8_t g_prevState = 0;
static const int8_t QEM[16] = {0, 1, -1, 0, -1, 0, 0, 1, 1, 0, 0, -1, 0, -1, 1, 0};

void IRAM_ATTR isrEncoder() {
  uint8_t s = (digitalRead(PIN_ENC_A) << 1) | digitalRead(PIN_ENC_B);
  g_ticks += QEM[(g_prevState << 2) | s];
  g_prevState = s;
}

PID pid(KP_DEFAULT, KI_DEFAULT, KD_DEFAULT, -PWM_MAX, PWM_MAX);
float setpointRpm = 0;
bool running = false;
bool telemetry = true;
float speedRpm = 0;   // vitesse filtrée

void driveMotor(float u) {
  const bool fwd = u >= 0;
  digitalWrite(PIN_IN1, fwd);
  digitalWrite(PIN_IN2, !fwd);
  ledcWrite(PIN_PWM, (uint32_t)constrain(fabsf(u), 0.0f, (float)PWM_MAX));
}

void stopMotor() {
  digitalWrite(PIN_IN1, LOW);
  digitalWrite(PIN_IN2, LOW);
  ledcWrite(PIN_PWM, 0);
}

void handleCommand(String line) {
  line.trim(); line.toUpperCase();
  if (!line.length()) return;
  int sp = line.indexOf(' ');
  String cmd = sp < 0 ? line : line.substring(0, sp);
  float val = sp < 0 ? 0 : line.substring(sp + 1).toFloat();

  if (cmd == "SP") { setpointRpm = constrain(val, -MAX_RPM, MAX_RPM); }
  else if (cmd == "KP") pid.setGains(val, pid.ki(), pid.kd());
  else if (cmd == "KI") pid.setGains(pid.kp(), val, pid.kd());
  else if (cmd == "KD") pid.setGains(pid.kp(), pid.ki(), val);
  else if (cmd == "RUN") { pid.reset(); running = true; }
  else if (cmd == "STOP") { running = false; stopMotor(); pid.reset(); }
  else if (cmd == "TEL") telemetry = line.endsWith("ON");
  else if (cmd == "GAINS") Serial.printf("# Kp=%.4f Ki=%.4f Kd=%.4f SP=%.1f\n", pid.kp(), pid.ki(), pid.kd(), setpointRpm);
  else if (cmd == "HELP") Serial.println("# SP x | RUN | STOP | KP x | KI x | KD x | GAINS | TEL ON/OFF");
  else Serial.println("# commande inconnue (HELP)");
}

void setup() {
  Serial.begin(115200);
  pinMode(PIN_ENC_A, INPUT); pinMode(PIN_ENC_B, INPUT);
  pinMode(PIN_IN1, OUTPUT); pinMode(PIN_IN2, OUTPUT);
  ledcAttach(PIN_PWM, PWM_FREQ_HZ, PWM_RES_BITS);
  stopMotor();
  g_prevState = (digitalRead(PIN_ENC_A) << 1) | digitalRead(PIN_ENC_B);
  attachInterrupt(PIN_ENC_A, isrEncoder, CHANGE);
  attachInterrupt(PIN_ENC_B, isrEncoder, CHANGE);
  Serial.println("# ESP32 PID moteur CC pret. Tapez HELP.");
}

void loop() {
  static String rx;
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n') { handleCommand(rx); rx = ""; } else if (c != '\r') rx += c;
  }

  static uint32_t last = 0;
  const uint32_t now = millis();
  if (now - last < TS_MS) return;
  const float dt = (now - last) / 1000.0f;
  last = now;

  noInterrupts(); long t = g_ticks; g_ticks = 0; interrupts();
  const float rpmRaw = (t / (float)COUNTS_PER_REV) * 60.0f / dt;
  speedRpm += SPEED_FILTER_ALPHA * (rpmRaw - speedRpm);

  float u = 0;
  if (running) { u = pid.update(setpointRpm, speedRpm, dt); driveMotor(u); }

  if (telemetry) Serial.printf("%lu,%.1f,%.1f,%.1f\n", now, running ? setpointRpm : 0.0f, speedRpm, u);
}
