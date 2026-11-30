// Tests unitaires du PID sur PC :  g++ -I../include test_pid.cpp -o test_pid && ./test_pid
#include <cassert>
#include <cmath>
#include <cstdio>
#include "pid.h"

int main() {
  // 1) Saturation de la sortie
  { PID pid(10, 0, 0, -255, 255);
    assert(pid.update(1000, 0, 0.02f) == 255);
    assert(pid.update(-1000, 0, 0.02f) == -255); }

  // 2) Anti-windup : l'intégrale ne diverge pas pendant la saturation
  { PID pid(1, 5, 0, -255, 255);
    for (int i = 0; i < 1000; i++) pid.update(5000, 0, 0.02f);
    assert(std::fabs(pid.integral()) < 400);  // borné (sans anti-windup : ~5e5) }
  }

  // 3) Convergence sur un système du 1er ordre : y' = (-y + 0.5 u)/tau
  { PID pid(0.8f, 3.0f, 0.0f, -255, 255);
    float y = 0, tau = 0.2f, dt = 0.02f;
    for (int k = 0; k < 500; k++) { float u = pid.update(100, y, dt); y += dt * (-y + 0.5f * u) / tau; }
    assert(std::fabs(y - 100) < 0.5f); }

  // 4) Pas de "kick" dérivé sur un échelon de consigne
  { PID pid(0, 0, 1.0f, -255, 255);
    pid.update(0, 0, 0.02f);
    assert(std::fabs(pid.update(500, 0, 0.02f)) < 1e-6); }

  std::puts("Tous les tests PID passent.");
  return 0;
}
