#pragma once
// Décision d'alerte à partir des probabilités par image : lissage + hystérésis + durée minimale.
// Évite les fausses alertes sur un clignement isolé. Pur C++ : testé sur PC (test/test_decision.cpp).
#include <cstdint>

class DrowsinessDecision {
 public:
  DrowsinessDecision(float alpha = 0.3f, float onThr = 0.65f, float offThr = 0.40f, uint16_t holdFrames = 8)
      : alpha_(alpha), on_(onThr), off_(offThr), hold_(holdFrames) {}

  // pDrowsy : probabilité "somnolent" de la dernière image (0..1). Retourne true si l'alerte est active.
  bool update(float pDrowsy) {
    ema_ += alpha_ * (pDrowsy - ema_);
    if (!alarm_) {
      count_ = (ema_ > on_) ? count_ + 1 : 0;
      if (count_ >= hold_) { alarm_ = true; count_ = 0; }
    } else if (ema_ < off_) {
      alarm_ = false;
    }
    return alarm_;
  }
  float smoothed() const { return ema_; }
  bool alarm() const { return alarm_; }
  void reset() { ema_ = 0; count_ = 0; alarm_ = false; }

 private:
  float alpha_, on_, off_, ema_ = 0;
  uint16_t hold_, count_ = 0;
  bool alarm_ = false;
};
