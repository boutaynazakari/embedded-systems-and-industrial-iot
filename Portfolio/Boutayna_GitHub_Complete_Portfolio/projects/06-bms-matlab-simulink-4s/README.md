# 4-Cell Li-ion BMS Modelling and Simulation

> **Academic MATLAB/Simulink project**  
> **Technologies:** MATLAB · Simulink · Li-ion battery · Coulomb counting · SOC · Protection logic

## Overview

Simulation of a four-cell Li-ion battery management system, including cell-voltage monitoring, SOC estimation by Coulomb counting and over/undervoltage detection.

## Scope and documented facts

- Model scope: 4 Li-ion cells.
- SOC estimated using Coulomb counting.
- Cell voltage monitoring and overvoltage/undervoltage detection were modelled.
- Simulation included SOC evolution and protection verification.

## Repository structure

```text
06-bms-matlab-simulink-4s/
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

Do not claim active/passive balancing, Kalman filtering, thermal modelling or automotive-grade validation unless these were actually implemented. The CV summary does not establish those features.

## Public technical references

The links below are **learning references and examples**, not evidence that their code was written by me. Review each repository's license before reusing any code.

- [Battery-Management-System-BMS](https://github.com/hameed666/Battery-Management-System-BMS)
- [Automotive-BMS-Simulation](https://github.com/yasser-moussi/Automotive-BMS-Simulation)

## Author

**Boutayna Zakari** · ENSAM Casablanca
