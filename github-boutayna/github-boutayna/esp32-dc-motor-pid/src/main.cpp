// Asservissement de vitesse PID d'un moteur CC - ESP32 (Arduino core 3.x)
#include <Arduino.h>

// --- Broches (à adapter) ---
const int PIN_ENC_A = 34, PIN_ENC_B = 35;
const int PIN_PWM = 25, PIN_IN1 = 26, PIN_IN2 = 27;

// --- Paramètres ---
const float PPR = 600.0f;           // impulsions par tour (à adapter)
const uint32_t TS_MS = 20;          // période d'échantillonnage
float Kp = 1.0f, Ki = 0.5f, Kd = 0.0f;
float setpointRPM = 100.0f;

volatile long ticks = 0;
void IRAM_ATTR isrA() { (digitalRead(PIN_ENC_A) == digitalRead(PIN_ENC_B)) ? ticks-- : ticks++; }

float integral = 0, prevErr = 0;

void setup() {
  Serial.begin(115200);
  pinMode(PIN_ENC_A, INPUT); pinMode(PIN_ENC_B, INPUT);
  pinMode(PIN_IN1, OUTPUT); pinMode(PIN_IN2, OUTPUT);
  attachInterrupt(PIN_ENC_A, isrA, CHANGE);
  ledcAttach(PIN_PWM, 20000, 8);    // 20 kHz, 8 bits
}

void loop() {
  static uint32_t last = 0;
  if (millis() - last < TS_MS) return;
  last = millis();

  noInterrupts(); long t = ticks; ticks = 0; interrupts();
  float rpm = (t / PPR) * (60000.0f / TS_MS);

  float err = setpointRPM - rpm;
  integral += err * (TS_MS / 1000.0f);
  integral = constrain(integral, -255, 255);            // anti-windup
  float d = (err - prevErr) / (TS_MS / 1000.0f);
  prevErr = err;
  float u = Kp * err + Ki * integral + Kd * d;

  digitalWrite(PIN_IN1, u >= 0); digitalWrite(PIN_IN2, u < 0);
  ledcWrite(PIN_PWM, (uint32_t)constrain(fabsf(u), 0, 255));

  Serial.printf("%.1f,%.1f,%.1f\n", setpointRPM, rpm, u);  // consigne, mesure, commande
}
