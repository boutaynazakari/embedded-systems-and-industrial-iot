// g++ -std=c++11 -I../include test_decision.cpp -o t && ./t
#include <cassert>
#include <cstdio>
#include "decision.h"

int main() {
  // clignement isolé (3 images) : pas d'alerte
  { DrowsinessDecision d; for (int i = 0; i < 20; i++) assert(!d.update(0.05f));
    for (int i = 0; i < 3; i++) assert(!d.update(0.95f));
    for (int i = 0; i < 20; i++) assert(!d.update(0.05f)); }

  // fermeture prolongée : alerte après lissage + durée minimale
  { DrowsinessDecision d; int firstAlarm = -1;
    for (int i = 0; i < 40; i++) if (d.update(0.95f) && firstAlarm < 0) firstAlarm = i;
    assert(firstAlarm > 3 && firstAlarm < 20); }

  // hystérésis : l'alerte persiste tant que la moyenne reste > seuil bas, puis s'éteint
  { DrowsinessDecision d; for (int i = 0; i < 40; i++) d.update(0.95f); assert(d.alarm());
    d.update(0.5f); assert(d.alarm());
    for (int i = 0; i < 30; i++) d.update(0.0f); assert(!d.alarm()); }

  // une alerte ne se rallume pas sur du bruit moyen (p = 0.5 < seuil haut)
  { DrowsinessDecision d; for (int i = 0; i < 100; i++) assert(!d.update(0.5f)); }

  std::puts("Tous les tests de décision passent.");
  return 0;
}
