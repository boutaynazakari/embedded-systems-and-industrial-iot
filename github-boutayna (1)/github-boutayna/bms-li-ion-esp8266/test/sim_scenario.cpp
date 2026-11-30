// Scénario de simulation : cellule 1S, défauts injectés, sortie CSV. Utilise exactement bms_logic.h.
// g++ -std=c++11 -I../firmware/include sim_scenario.cpp -o sim && ./sim > ../docs/scenario.csv
#include <cstdio>
#include "bms_logic.h"
using namespace bms;

int main() {
  Limits lim; Protection prot(lim); SocEstimator soc(2.0f); soc.initFromOcv(3.90f);
  const float dt = 0.1f, R = 0.08f;
  std::puts("t_s,v_cell,current_a,temp_c,soc_pct,mosfet_on,faults");
  for (int k = 0; k < 2400; k++) {
    float t = k * dt, demand = 0, temp = 25, vOffset = 0;
    if (t < 40) demand = -0.8f;                       // décharge normale
    else if (t < 41) demand = -6.0f;                  // court-circuit bref -> surintensité
    else if (t < 60) demand = -0.8f;                  // reprise après temporisation
    else if (t < 120) { demand = -0.8f; temp = 25 + 40.0f * (t - 60) / 30.0f; if (t > 90) temp = 65 - 22.0f * (t - 90) / 30.0f; }  // échauffement puis refroidissement
    else if (t < 150) demand = -0.8f;
    else if (t < 200) demand = +1.0f;                 // charge
    if (t >= 200) { demand = +1.0f; vOffset = (t < 204) ? 0.60f : 0.0f; }   // défaut chargeur : +0.6 V pendant 4 s
    static float prevOn = 1;
    float i = prevOn ? demand : 0;                    // MOSFET ouvert -> courant nul
    float v = SocEstimator::ocvToSoc(0) * 0;           // (placeholder évité)
    // tension à vide approx. inverse de la table OCV
    float s = soc.soc();
    static const float V[] = {3.00f, 3.30f, 3.60f, 3.70f, 3.80f, 3.90f, 4.00f, 4.10f, 4.20f};
    static const float S[] = {0, 5, 20, 40, 60, 75, 85, 95, 100};
    float ocv = 4.2f;
    for (int j = 0; j < 8; j++) if (s <= S[j + 1]) { ocv = V[j] + (V[j + 1] - V[j]) * (s - S[j]) / (S[j + 1] - S[j]); break; }
    v = ocv + i * R + vOffset;
    Output o = prot.update({v, i, temp, dt});
    soc.update(i, dt);
    prevOn = o.mosfetOn;
    std::printf("%.1f,%.3f,%.2f,%.1f,%.1f,%d,%d\n", t, v, i, temp, soc.soc(), o.mosfetOn, o.faults);
  }
  return 0;
}
