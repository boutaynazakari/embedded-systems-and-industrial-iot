#pragma once
// Régulateur PID discret : dérivée sur la mesure (filtrée) + anti-windup conditionnel.
// Code indépendant d'Arduino : testable sur PC (voir test/test_pid.cpp).
class PID {
 public:
  PID(float kp, float ki, float kd, float outMin, float outMax, float dAlpha = 0.2f)
      : kp_(kp), ki_(ki), kd_(kd), outMin_(outMin), outMax_(outMax), dAlpha_(dAlpha) {}

  void setGains(float kp, float ki, float kd) { kp_ = kp; ki_ = ki; kd_ = kd; }
  void reset() { integral_ = 0; dFilt_ = 0; first_ = true; }
  float kp() const { return kp_; }
  float ki() const { return ki_; }
  float kd() const { return kd_; }

  // setpoint, mesure, période d'échantillonnage dt en secondes
  float update(float setpoint, float meas, float dt) {
    const float err = setpoint - meas;
    if (first_) { prevMeas_ = meas; first_ = false; }
    const float dRaw = -(meas - prevMeas_) / dt;
    dFilt_ += dAlpha_ * (dRaw - dFilt_);
    prevMeas_ = meas;

    const float p = kp_ * err;
    const float d = kd_ * dFilt_;
    const float iCand = integral_ + ki_ * err * dt;
    const float uUnsat = p + iCand + d;
    float u = uUnsat;
    if (u > outMax_) u = outMax_;
    if (u < outMin_) u = outMin_;
    // On n'intègre que si la sortie n'est pas saturée, ou si l'erreur ramène vers la zone linéaire
    if (u == uUnsat || (uUnsat > outMax_ && err < 0) || (uUnsat < outMin_ && err > 0))
      integral_ = iCand;
    return u;
  }

  float integral() const { return integral_; }

 private:
  float kp_, ki_, kd_, outMin_, outMax_, dAlpha_;
  float integral_ = 0, prevMeas_ = 0, dFilt_ = 0;
  bool first_ = true;
};
