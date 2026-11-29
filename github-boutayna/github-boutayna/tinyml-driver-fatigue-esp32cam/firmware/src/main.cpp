// Squelette firmware : capture -> prétraitement -> inférence TFLite Micro -> alerte.
// À compléter avec model_data.cc généré par `xxd -i`.
#include <Arduino.h>
#include "esp_camera.h"

void setup() {
  Serial.begin(115200);
  // TODO: configurer la caméra (esp_camera_init) avec le brochage AI-Thinker
  // TODO: initialiser l'interpréteur TFLite Micro avec g_model_data
}

void loop() {
  // TODO: camera_fb_t* fb = esp_camera_fb_get();
  // TODO: redimensionner en 96x96 niveaux de gris, quantifier en int8
  // TODO: interpreter->Invoke(); lire la sortie et déclencher l'alerte (buzzer/LED)
  delay(100);
}
