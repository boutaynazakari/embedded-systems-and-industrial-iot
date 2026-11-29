# Four-Cell Li-ion Battery SOC and Protection Simulation

**MATLAB/Simulink · Coulomb Counting · Cell Voltage Monitoring · State Logic**

> Original engineering project concept and implementation plan.

## 1. Problem statement

A battery controller needs to estimate state of charge and detect cell voltages outside configured operating limits.

## 2. Objective

Create a four-cell battery simulation with SOC estimation by Coulomb counting, cell-voltage monitoring and overvoltage/undervoltage fault logic.

## 3. Proposed system architecture

- Four cell voltage signals or a four-cell battery model
- Current measurement signal and sampling time
- Initial SOC parameter and Coulomb-counting estimator
- Per-cell voltage limit comparison
- Fault state logic with hysteresis and reset conditions
- Scope plots for SOC, cell voltages and protection flags

## 4. Engineering work plan

1. Define cell capacity, initial SOC and current sign convention.
2. Create a four-cell signal model or use a documented battery block.
3. Implement Coulomb counting with unit-consistent integration.
4. Add individual cell-voltage limit checks.
5. Implement fault latching and reset conditions.
6. Run charge/discharge scenarios and analyze estimation drift.

## 5. Verification and validation plan

- [ ] Verify SOC change for a known constant current and duration.
- [ ] Check SOC saturation at the defined limits.
- [ ] Inject one-cell overvoltage and undervoltage conditions.
- [ ] Verify fault flags and reset behavior.
- [ ] Compare SOC estimate with the simulation's reference SOC if available.

## 6. Expected deliverables

- Simulink architecture
- SOC calculation note
- Protection logic diagram
- Simulation scenarios
- Scope plots
- Validation report

## 7. Tools and equipment

MATLAB/Simulink, Simulink Test or scripted test cases, four-cell battery model or controlled signal sources

## 8. Repository structure

```text
06-4s-battery-soc-simulation/
├── README.md
├── docs/          # Requirements, diagrams, calculations
├── design/        # Schematics, Simulink models, PLC/HMI design
├── firmware/      # Add your own embedded code, if applicable
├── tests/         # Test procedures and test records
└── results/       # Actual plots, measurements and screenshots
```

## 9. Project status

**Status: Project specification / planned implementation.**

This is a simulation study, not a production BMS. Coulomb counting accuracy depends on current-sensor offset, capacity assumptions and initial SOC.

Do not mark this project as completed until the design, implementation and tests have actually been carried out. Replace expected deliverables with your own verified evidence.

## Author

**Boutayna Zakari** · ENSAM Casablanca
