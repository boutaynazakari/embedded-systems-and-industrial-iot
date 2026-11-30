// g++ -std=c++11 -I../firmware/include test_bms.cpp -o test_bms && ./test_bms
#include <cassert>
#include <cmath>
#include <cstdio>
#include "bms_logic.h"
using namespace bms;

static Measurements M(float v, float i, float t) { return {v, i, t, 0.1f}; }
static Output run(Protection& p, int n, Measurements m) { Output o{}; for (int k = 0; k < n; k++) o = p.update(m); return o; }

int main() {
  // Fonctionnement normal : MOSFET fermé
  { Protection p; assert(run(p, 10, M(3.7f, -0.5f, 25)).mosfetOn); }

  // Surtension : déclenchement après le temps de filtrage, pas avant
  { Protection p;
    assert(run(p, 2, M(4.30f, 0, 25)).mosfetOn);                 // 2 échantillons < debounce (3)
    Output o = run(p, 1, M(4.30f, 0, 25));
    assert(!o.mosfetOn && (o.faults & FAULT_OV));
    // hystérésis : 4.20 V ne rétablit pas (seuil 4.15 V)
    assert(!run(p, 10, M(4.20f, 0, 25)).mosfetOn);
    assert(run(p, 3, M(4.10f, 0, 25)).mosfetOn); }

  // Un pic isolé ne déclenche pas
  { Protection p; run(p, 5, M(3.7f, 0, 25));
    p.update(M(4.5f, 0, 25));
    assert(run(p, 5, M(3.7f, 0, 25)).mosfetOn); }

  // Sous-tension
  { Protection p; Output o = run(p, 3, M(2.5f, 0, 25)); assert(!o.mosfetOn && (o.faults & FAULT_UV)); }

  // Surchauffe + hystérésis
  { Protection p;
    Output o = run(p, 3, M(3.7f, -1, 65)); assert(!o.mosfetOn && (o.faults & FAULT_OT));
    assert(!run(p, 5, M(3.7f, 0, 55)).mosfetOn);
    assert(run(p, 3, M(3.7f, 0, 45)).mosfetOn); }

  // Charge à froid interdite, décharge à froid permise
  { Protection p; assert(!run(p, 3, M(3.7f, 0.5f, -5)).mosfetOn); }
  { Protection p; assert(run(p, 5, M(3.7f, -0.5f, -5)).mosfetOn); }

  // Surintensité de décharge : coupure, temporisation, nouvel essai
  { Protection p;
    Output o = run(p, 3, M(3.6f, -5.0f, 25)); assert(!o.mosfetOn && (o.faults & FAULT_OC_DSG));
    o = run(p, 40, M(3.6f, 0, 25)); assert(!o.mosfetOn);         // encore en temporisation
    o = run(p, 20, M(3.6f, 0, 25)); assert(o.mosfetOn); }        // essai de remise en service

  // Court-circuit persistant : verrouillage définitif après N essais
  { Protection p; Output o{};
    for (int trip = 0; trip < 6; trip++) { run(p, 3, M(3.6f, -9.0f, 25)); o = run(p, 60, M(3.6f, 0, 25)); }
    assert(p.latched() && !o.mosfetOn);
    p.reset(); assert(run(p, 5, M(3.7f, 0, 25)).mosfetOn); }

  // Capteur défaillant -> coupure immédiate (fail-safe)
  { Protection p; Output o = p.update(M(NAN, 0, 25)); assert(!o.mosfetOn && (o.faults & FAULT_SENSOR));
    o = p.update(M(3.7f, 0, 200)); assert(!o.mosfetOn); }

  // Pack 2S : seuils appliqués par cellule
  { Limits l; l.cellsSeries = 2; Protection p(l);
    assert(run(p, 5, M(8.2f, 0, 25)).mosfetOn);                  // 4.1 V / cellule : OK
    assert(!run(p, 3, M(8.6f, 0, 25)).mosfetOn); }               // 4.3 V / cellule : OV

  // NTC 10k : 25 °C quand Rntc = R0, valeurs cohérentes
  { float t25 = ntcTempC(1.65f, 3.3f); assert(std::fabs(t25 - 25.0f) < 0.1f);
    assert(ntcTempC(1.0f, 3.3f) > 25.0f);                        // tension plus basse -> NTC plus chaude
    assert(std::isnan(ntcTempC(0.0f, 3.3f))); }

  // SoC
  { assert(std::fabs(SocEstimator::ocvToSoc(3.70f) - 40) < 0.01f);
    SocEstimator s(2.0f); s.initFromOcv(4.00f);
    float before = s.soc(); s.update(-2.0f, 3600.0f);            // décharge 2 A pendant 1 h = 2 Ah
    assert(s.soc() == 0.0f && before > 0);
    SocEstimator s2(2.0f); s2.initFromOcv(3.70f); s2.update(-1.0f, 1800.0f);   // 0.5 Ah = 25 %
    assert(std::fabs(s2.soc() - 15.0f) < 0.01f); }

  std::puts("Tous les tests BMS passent.");
  return 0;
}
