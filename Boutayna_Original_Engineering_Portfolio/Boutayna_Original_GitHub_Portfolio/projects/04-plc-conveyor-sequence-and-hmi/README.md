# PLC-Based Conveyor Sorting and HMI Supervision

**Siemens S7-300 · TIA Portal / STEP 7 · Sensors · Actuators · HMI**

> Original engineering project concept and implementation plan.

## 1. Problem statement

A small industrial conveyor requires a clear operating sequence, safe start/stop behavior, object detection and fault supervision.

## 2. Objective

Design and simulate a PLC-controlled conveyor cell with automatic and manual modes, object detection, actuator sequencing and an operator HMI.

## 3. Proposed system architecture

- PLC with digital input and output modules
- Start, stop, reset and emergency-stop signals
- Photoelectric sensor for object detection
- Conveyor motor command and sorting actuator outputs
- Interlocks and timeout-based fault detection
- HMI for mode selection, status, counters and alarms

## 4. Engineering work plan

1. Write the functional specification and I/O list.
2. Draw the Grafcet / sequence chart and define operating states.
3. Implement automatic and manual modes in the PLC.
4. Add interlocks, startup conditions and fault handling.
5. Design HMI pages for overview, manual controls, alarms and counters.
6. Simulate normal cycles, sensor faults and actuator timeouts.

## 5. Verification and validation plan

- [ ] Check that the conveyor cannot start before required conditions are met.
- [ ] Verify the complete automatic sequence.
- [ ] Test stop, reset and emergency-stop behavior.
- [ ] Simulate a sensor that remains active or fails to activate.
- [ ] Verify alarm messages and production counter behavior.

## 6. Expected deliverables

- Functional analysis
- I/O allocation table
- Grafcet
- PLC program
- HMI screens
- Simulation and validation report

## 7. Tools and equipment

Siemens S7-300 or PLCSIM-compatible PLC environment, STEP 7 / TIA Portal as supported, HMI runtime, sensors and actuator simulation

## 8. Repository structure

```text
04-plc-conveyor-sequence-and-hmi/
├── README.md
├── docs/          # Requirements, diagrams, calculations
├── design/        # Schematics, Simulink models, PLC/HMI design
├── firmware/      # Add your own embedded code, if applicable
├── tests/         # Test procedures and test records
└── results/       # Actual plots, measurements and screenshots
```

## 9. Project status

**Status: Project specification / planned implementation.**

Use the exact PLC model and software version available in the lab. Safety functions must not rely solely on standard PLC logic.

Do not mark this project as completed until the design, implementation and tests have actually been carried out. Replace expected deliverables with your own verified evidence.

## Author

**Boutayna Zakari** · ENSAM Casablanca
