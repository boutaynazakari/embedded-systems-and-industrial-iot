#pragma once
// Logique de protection et d'estimation d'un BMS Li-ion.
// Pur C++ (aucune dépendance Arduino) : testable sur PC, réutilisable sur STM32/ESP32.
// Convention de courant : positif = charge, négatif = décharge.
#include <cmath>
#include <cstdint>

namespace bms {

enum Fault : uint8_t {
  FAULT_NONE = 0,
  FAULT_OV = 1 << 0,        // surtension
  FAULT_UV = 1 << 1,        // sous-tension
  FAULT_OC_DSG = 1 << 2,    // surintensité en décharge
  FAULT_OC_CHG = 1 << 3,    // surintensité en charge
  FAULT_OT = 1 << 4,        // surchauffe
  FAULT_UT_CHG = 1 << 5,    // charge à trop basse température
  FAULT_SENSOR = 1 << 6     // mesure invalide (fail-safe)
};

struct Limits {
  uint8_t cellsSeries = 1;
  float vCellMax = 4.25f, vCellMaxRecover = 4.15f;
  float vCellMin = 2.80f, vCellMinRecover = 3.00f;
  float iDischargeMax = 3.0f;           // A (valeur absolue)
  float iChargeMax = 1.5f;              // A
  float tMax = 60.0f, tMaxRecover = 50.0f;      // °C
  float tMinCharge = 0.0f, tMinChargeRecover = 5.0f;
  uint8_t debounce = 3;                 // échantillons consécutifs avant déclenchement / rétablissement
  uint16_t ocLockoutSamples = 50;       // délai avant nouvel essai après surintensité (50 x 100 ms = 5 s)
  uint8_t ocMaxRetries = 3;             // au-delà : verrouillage définitif jusqu'à reset()
};

struct Measurements {
  float vPack, current, tempC;
  float dtSec;
};

struct Output {
  bool mosfetOn;
  uint8_t faults;
  bool latched;
};

class Protection {
 public:
  explicit Protection(const Limits& l = Limits()) : lim_(l) {}

  void reset() { *this = Protection(lim_); }

  Output update(const Measurements& m) {
    const float vCell = m.vPack / lim_.cellsSeries;

    if (!valid(m)) {
      faults_ |= FAULT_SENSOR;
      return out();
    }
    faults_ &= ~FAULT_SENSOR;

    track(FAULT_OV, vCell > lim_.vCellMax, vCell < lim_.vCellMaxRecover);
    track(FAULT_UV, vCell < lim_.vCellMin, vCell > lim_.vCellMinRecover);
    track(FAULT_OT, m.tempC > lim_.tMax, m.tempC < lim_.tMaxRecover);
    // la charge à froid n'est dangereuse que si on charge réellement
    track(FAULT_UT_CHG, m.tempC < lim_.tMinCharge && m.current > 0.05f, m.tempC > lim_.tMinChargeRecover);

    // Surintensités : la coupure ouvre le circuit (courant mesuré ~ 0), donc le rétablissement
    // passe par une temporisation puis un nouvel essai, avec nombre d'essais limité.
    if (!latched_) {
      const bool ocD = m.current < -lim_.iDischargeMax;
      const bool ocC = m.current > lim_.iChargeMax;
      ocCount_ = (ocD || ocC) ? ocCount_ + 1 : 0;
      if (ocCount_ >= lim_.debounce && !(faults_ & (FAULT_OC_DSG | FAULT_OC_CHG))) {
        faults_ |= ocD ? FAULT_OC_DSG : FAULT_OC_CHG;
        lockout_ = lim_.ocLockoutSamples;
        if (++ocTrips_ > lim_.ocMaxRetries) latched_ = true;
      }
    }
    if ((faults_ & (FAULT_OC_DSG | FAULT_OC_CHG)) && !latched_) {
      if (lockout_ > 0) lockout_--;
      else faults_ &= ~(FAULT_OC_DSG | FAULT_OC_CHG);
    }
    return out();
  }

  uint8_t faults() const { return faults_; }
  bool latched() const { return latched_; }

 private:
  bool valid(const Measurements& m) const {
    return std::isfinite(m.vPack) && std::isfinite(m.current) && std::isfinite(m.tempC) &&
           m.vPack > 0.5f && m.vPack < 5.0f * lim_.cellsSeries && m.tempC > -40.0f && m.tempC < 125.0f;
  }

  // Déclenche après `debounce` échantillons mauvais, rétablit après `debounce` échantillons bons (hystérésis)
  void track(uint8_t flag, bool bad, bool good) {
    uint8_t& c = counters_[idx(flag)];
    if (!(faults_ & flag)) {
      c = bad ? c + 1 : 0;
      if (c >= lim_.debounce) { faults_ |= flag; c = 0; }
    } else {
      c = good ? c + 1 : 0;
      if (c >= lim_.debounce) { faults_ &= ~flag; c = 0; }
    }
  }
  static int idx(uint8_t flag) { int i = 0; while (flag >>= 1) i++; return i; }

  Output out() const { return {faults_ == FAULT_NONE && !latched_, faults_, latched_}; }

  Limits lim_;
  uint8_t faults_ = 0;
  uint8_t counters_[8] = {0};
  uint8_t ocCount_ = 0, ocTrips_ = 0;
  uint16_t lockout_ = 0;
  bool latched_ = false;
};

// ---- Thermistance NTC (équation Beta), montage : Vcc - Rfixe - ADC - NTC - GND ----
inline float ntcTempC(float vAdc, float vcc, float rFixed = 10000.0f, float r0 = 10000.0f,
                      float beta = 3950.0f, float t0C = 25.0f) {
  if (vAdc <= 0.001f || vAdc >= vcc - 0.001f) return NAN;   // capteur ouvert / court-circuité
  const float rNtc = rFixed * vAdc / (vcc - vAdc);
  const float t0K = t0C + 273.15f;
  return 1.0f / (1.0f / t0K + std::log(rNtc / r0) / beta) - 273.15f;
}

// ---- État de charge : tension à vide (OCV) au repos + comptage coulomb ----
class SocEstimator {
 public:
  explicit SocEstimator(float capacityAh) : capAh_(capacityAh) {}

  // à appeler une fois au démarrage, batterie au repos
  void initFromOcv(float vCell) { soc_ = ocvToSoc(vCell); }

  void update(float currentA, float dtSec) {
    soc_ += currentA * dtSec / (capAh_ * 3600.0f) * 100.0f;
    if (soc_ > 100.0f) soc_ = 100.0f;
    if (soc_ < 0.0f) soc_ = 0.0f;
  }
  float soc() const { return soc_; }

  // Table typique Li-ion NMC/NCA 1 cellule (à calibrer sur votre cellule)
  static float ocvToSoc(float v) {
    static const float V[] = {3.00f, 3.30f, 3.60f, 3.70f, 3.80f, 3.90f, 4.00f, 4.10f, 4.20f};
    static const float S[] = {0, 5, 20, 40, 60, 75, 85, 95, 100};
    if (v <= V[0]) return 0;
    if (v >= V[8]) return 100;
    for (int i = 0; i < 8; i++)
      if (v < V[i + 1]) return S[i] + (S[i + 1] - S[i]) * (v - V[i]) / (V[i + 1] - V[i]);
    return 100;
  }

 private:
  float capAh_, soc_ = 0;
};

}  // namespace bms
