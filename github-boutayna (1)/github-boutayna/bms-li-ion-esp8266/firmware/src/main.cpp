// BMS Li-ion (1 à 4 cellules en série) - ESP8266 NodeMCU
//  - INA219 (I2C) : tension pack + courant (shunt 0,1 ohm)
//  - NTC 10k sur A0 : température
//  - MOSFET de coupure piloté par D5
//  - Serveur web : http://<ip>/  (JSON des mesures)
#include <Arduino.h>
#include <ESP8266WiFi.h>
#include <ESP8266WebServer.h>
#include <Wire.h>
#include <Adafruit_INA219.h>
#include "bms_logic.h"
#include "secrets.h"   // à créer depuis secrets.h.example

// ---- Configuration matérielle ----
constexpr int PIN_MOSFET = D5;       // HIGH = batterie connectée à la charge
constexpr int PIN_LED = LED_BUILTIN; // LED allumée = défaut (active à LOW sur NodeMCU)
constexpr float VCC_ADC = 3.3f;
constexpr float ADC_DIVIDER = 3.2f;  // NodeMCU : diviseur interne 220k/100k -> pleine échelle 3,2 V sur A0
constexpr float PACK_CAPACITY_AH = 2.0f;
constexpr uint8_t CELLS_SERIES = 1;
constexpr uint32_t PERIOD_MS = 100;

Adafruit_INA219 ina;
ESP8266WebServer server(80);
bms::Limits limits;
bms::Protection protection;
bms::SocEstimator soc(PACK_CAPACITY_AH);

// Dernières valeurs (pour le serveur web)
float g_v = 0, g_i = 0, g_t = 0;
bms::Output g_out{false, 0, false};

float readTempC() {
  float vAdc = analogRead(A0) / 1023.0f * VCC_ADC;   // pleine échelle de la carte
  return bms::ntcTempC(vAdc, VCC_ADC);
}

void handleJson() {
  char buf[256];
  snprintf(buf, sizeof(buf),
           "{\"v_pack\":%.3f,\"v_cell\":%.3f,\"current_a\":%.3f,\"temp_c\":%.1f,"
           "\"soc_pct\":%.1f,\"mosfet_on\":%s,\"faults\":%u,\"latched\":%s}",
           g_v, g_v / CELLS_SERIES, g_i, g_t, soc.soc(), g_out.mosfetOn ? "true" : "false",
           g_out.faults, g_out.latched ? "true" : "false");
  server.send(200, "application/json", buf);
}

void handleReset() {   // déverrouillage manuel (après vérification physique de la batterie !)
  protection.reset();
  server.send(200, "text/plain", "reset");
}

void setup() {
  Serial.begin(115200);
  pinMode(PIN_MOSFET, OUTPUT);
  digitalWrite(PIN_MOSFET, LOW);          // démarrage en sécurité : batterie déconnectée
  pinMode(PIN_LED, OUTPUT);

  limits.cellsSeries = CELLS_SERIES;
  protection = bms::Protection(limits);

  if (!ina.begin()) { Serial.println("# INA219 introuvable : arret"); while (true) delay(1000); }
  ina.setCalibration_32V_2A();

  soc.initFromOcv(ina.getBusVoltage_V() / CELLS_SERIES);   // batterie supposée au repos au démarrage

  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASS);
  server.on("/", handleJson);
  server.on("/reset", handleReset);
  server.begin();
  Serial.println("# BMS pret");
}

void loop() {
  server.handleClient();

  static uint32_t last = 0;
  const uint32_t now = millis();
  if (now - last < PERIOD_MS) return;
  const float dt = (now - last) / 1000.0f;
  last = now;

  g_v = ina.getBusVoltage_V();
  g_i = ina.getCurrent_mA() / 1000.0f;     // signe : positif si le courant entre dans la batterie (à vérifier au câblage)
  g_t = readTempC();

  g_out = protection.update({g_v, g_i, g_t, dt});
  digitalWrite(PIN_MOSFET, g_out.mosfetOn ? HIGH : LOW);
  digitalWrite(PIN_LED, g_out.faults ? LOW : HIGH);
  if (g_out.mosfetOn) soc.update(g_i, dt);

  static uint32_t lastPrint = 0;
  if (now - lastPrint > 1000) {
    lastPrint = now;
    Serial.printf("V=%.2f I=%.3f T=%.1f SoC=%.0f%% MOSFET=%d faults=0x%02X\n",
                  g_v, g_i, g_t, soc.soc(), g_out.mosfetOn, g_out.faults);
  }
}
