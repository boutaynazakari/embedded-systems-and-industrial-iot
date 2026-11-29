// BMS Li-ion - ESP8266 : mesure + protection par MOSFET (squelette)
#include <Arduino.h>

// --- Seuils : à ajuster selon la fiche technique de la cellule ---
const float V_MAX = 4.20f;   // V
const float I_MAX = 2.0f;    // A
const float T_MAX = 60.0f;   // °C

const int PIN_MOSFET = D1;   // grille du MOSFET de coupure

float readVoltage()     { /* TODO: ADC + diviseur de tension */ return 0; }
float readCurrent()     { /* TODO: capteur de courant (shunt/ACS712) */ return 0; }
float readTemperature() { /* TODO: NTC / DS18B20 */ return 0; }

void setup() {
  Serial.begin(115200);
  pinMode(PIN_MOSFET, OUTPUT);
  digitalWrite(PIN_MOSFET, HIGH);   // batterie connectée
}

void loop() {
  float v = readVoltage(), i = readCurrent(), t = readTemperature();
  bool fault = (v > V_MAX) || (fabsf(i) > I_MAX) || (t > T_MAX);

  if (fault) digitalWrite(PIN_MOSFET, LOW);   // coupure de protection

  Serial.printf("V=%.2f I=%.2f T=%.1f fault=%d\n", v, i, t, fault);
  delay(200);
}
