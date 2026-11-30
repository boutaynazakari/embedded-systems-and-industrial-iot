// Détection de fatigue du conducteur - ESP32-CAM AI-Thinker + TensorFlow Lite Micro
// Chaîne : capture 96x96 niveaux de gris -> CNN INT8 -> lissage/hystérésis -> buzzer + LED
//
// NB : le code TFLite Micro dépend de la version de la bibliothèque (API MicroInterpreter récente).
// Vérifier la compilation avec la version installée par PlatformIO ; non validé sur matériel dans ce dépôt.
#include <Arduino.h>
#include "esp_camera.h"
#include "camera_pins.h"
#include "decision.h"
#include "model_data.h"

#include <TensorFlowLite_ESP32.h>
#include "tensorflow/lite/micro/all_ops_resolver.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/schema/schema_generated.h"

constexpr int IMG = 96;
constexpr int PIN_BUZZER = 13;
constexpr int PIN_LED = 33;                 // LED rouge intégrée, active à LOW
constexpr size_t ARENA_SIZE = 200 * 1024;   // ajuster après interpreter->arena_used_bytes()
constexpr int IDX_DROWSY = 1;               // ordre des classes : {alert, drowsy} (cf. training/common.py)

static uint8_t* tensorArena = nullptr;
static tflite::MicroInterpreter* interpreter = nullptr;
static TfLiteTensor* input = nullptr;
static TfLiteTensor* output = nullptr;
static DrowsinessDecision decision;

bool initCamera() {
  camera_config_t c = {};
  c.ledc_channel = LEDC_CHANNEL_0; c.ledc_timer = LEDC_TIMER_0;
  c.pin_d0 = Y2_GPIO_NUM; c.pin_d1 = Y3_GPIO_NUM; c.pin_d2 = Y4_GPIO_NUM; c.pin_d3 = Y5_GPIO_NUM;
  c.pin_d4 = Y6_GPIO_NUM; c.pin_d5 = Y7_GPIO_NUM; c.pin_d6 = Y8_GPIO_NUM; c.pin_d7 = Y9_GPIO_NUM;
  c.pin_xclk = XCLK_GPIO_NUM; c.pin_pclk = PCLK_GPIO_NUM; c.pin_vsync = VSYNC_GPIO_NUM;
  c.pin_href = HREF_GPIO_NUM; c.pin_sccb_sda = SIOD_GPIO_NUM; c.pin_sccb_scl = SIOC_GPIO_NUM;
  c.pin_pwdn = PWDN_GPIO_NUM; c.pin_reset = RESET_GPIO_NUM;
  c.xclk_freq_hz = 20000000;
  c.pixel_format = PIXFORMAT_GRAYSCALE;     // pas de conversion couleur nécessaire
  c.frame_size = FRAMESIZE_96X96;           // résolution native du modèle : pas de redimensionnement
  c.fb_count = 1;
  c.fb_location = CAMERA_FB_IN_PSRAM;
  c.grab_mode = CAMERA_GRAB_LATEST;
  return esp_camera_init(&c) == ESP_OK;
}

bool initModel() {
  const tflite::Model* model = tflite::GetModel(g_model_data);
  if (model->version() != TFLITE_SCHEMA_VERSION) { Serial.println("# version de schema TFLite incompatible"); return false; }
  tensorArena = (uint8_t*)ps_malloc(ARENA_SIZE);      // PSRAM : l'ESP32 n'a pas assez de SRAM interne
  if (!tensorArena) { Serial.println("# allocation de l'arena impossible"); return false; }
  static tflite::AllOpsResolver resolver;
  static tflite::MicroInterpreter staticInterpreter(model, resolver, tensorArena, ARENA_SIZE);
  interpreter = &staticInterpreter;
  if (interpreter->AllocateTensors() != kTfLiteOk) { Serial.println("# AllocateTensors a echoue (arena trop petite ?)"); return false; }
  input = interpreter->input(0);
  output = interpreter->output(0);
  Serial.printf("# modele %u octets | arena utilisee %u octets\n", g_model_data_len, (unsigned)interpreter->arena_used_bytes());
  return true;
}

// Retourne la probabilité "somnolent" (0..1) ou -1 en cas d'erreur
float classifyFrame() {
  camera_fb_t* fb = esp_camera_fb_get();
  if (!fb) return -1;
  if (fb->width != IMG || fb->height != IMG || fb->len != IMG * IMG) { esp_camera_fb_return(fb); return -1; }

  // quantification de l'entrée avec les paramètres lus dans le modèle : q = round(pixel / scale) + zero_point
  const float s = input->params.scale;
  const int zp = input->params.zero_point;
  for (int i = 0; i < IMG * IMG; i++) {
    int q = (int)lroundf(fb->buf[i] / s) + zp;
    input->data.int8[i] = (int8_t)constrain(q, -128, 127);
  }
  esp_camera_fb_return(fb);

  if (interpreter->Invoke() != kTfLiteOk) return -1;
  return (output->data.int8[IDX_DROWSY] - output->params.zero_point) * output->params.scale;
}

void setup() {
  Serial.begin(115200);
  pinMode(PIN_BUZZER, OUTPUT); pinMode(PIN_LED, OUTPUT);
  digitalWrite(PIN_LED, HIGH);
  if (!initCamera()) { Serial.println("# camera KO"); while (true) delay(1000); }
  if (!initModel()) { while (true) delay(1000); }
  Serial.println("# systeme pret");
}

void loop() {
  const uint32_t t0 = micros();
  const float p = classifyFrame();
  const uint32_t dtUs = micros() - t0;
  if (p < 0) { delay(50); return; }

  const bool alarm = decision.update(p);
  digitalWrite(PIN_BUZZER, alarm);
  digitalWrite(PIN_LED, !alarm);
  Serial.printf("p_drowsy=%.2f lisse=%.2f alarme=%d  (%lu ms)\n", p, decision.smoothed(), alarm, (unsigned long)(dtUs / 1000));
}
