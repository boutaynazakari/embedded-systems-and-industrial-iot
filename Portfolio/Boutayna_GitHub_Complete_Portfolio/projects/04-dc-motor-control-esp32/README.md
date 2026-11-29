# Embedded DC Motor Control with ESP32

> **Academic embedded-systems project**  
> **Technologies:** ESP32 · Embedded C/C++ · PID · Incremental encoder · PWM · Monitoring interface

## Overview

Closed-loop control of a DC motor using PID regulation, encoder feedback and PWM actuation, with functional tests and a real-time monitoring interface.

## Scope and documented facts

- PID-based motor control was implemented.
- An incremental encoder was used for feedback.
- PWM was used for motor actuation.
- Functional tests and a real-time monitoring interface were completed.

## Repository structure

```text
04-dc-motor-control-esp32/
├── README.md
├── src/          # Add your original source code
├── docs/         # Diagrams, report extracts you may share, test protocol
├── results/      # Plots and measured results
└── references/   # Links to external technical references
```

## Reproducibility checklist

- [ ] Add original source files / model files
- [ ] Add wiring diagram or model architecture
- [ ] Document software versions and hardware configuration
- [ ] Explain how to build/run the project
- [ ] Add genuine test results and screenshots
- [ ] State known limitations

## Important scope note

Motor model, driver, encoder resolution, PID gains, sample time and interface protocol are not stated in the CV. Fill these from your real prototype; do not copy values from reference repositories.

## Public technical references

The links below are **learning references and examples**, not evidence that their code was written by me. Review each repository's license before reusing any code.

- [esp32](https://github.com/jtmoot/esp32)
- [esp32-dc-motor-pid-control](https://github.com/nhat-185/esp32-dc-motor-pid-control)
- [esp32-dc-motor-pid-control](https://github.com/tgbao-iiot/esp32-dc-motor-pid-control)

## Author

**Boutayna Zakari** · ENSAM Casablanca
