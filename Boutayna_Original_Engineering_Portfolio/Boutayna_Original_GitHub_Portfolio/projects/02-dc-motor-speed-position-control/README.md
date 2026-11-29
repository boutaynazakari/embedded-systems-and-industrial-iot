# DC Motor Speed and Position Control Platform

**ESP32 · PID · Encoder Feedback · PWM · H-Bridge**

> Original engineering project concept and implementation plan.

## 1. Problem statement

A motor drive must maintain a requested speed despite load changes and, where required, reach a target angular position.

## 2. Objective

Build a low-voltage motor-control platform with encoder feedback, selectable speed and position modes, and a serial or graphical monitoring interface.

## 3. Proposed system architecture

- DC motor coupled to an incremental quadrature encoder
- H-bridge motor driver with suitable current rating
- ESP32 for encoder counting and real-time control
- PID speed loop with adjustable setpoint and gains
- Optional position loop generating a speed reference
- Emergency stop and software limits

## 4. Engineering work plan

1. Select a motor, encoder and driver based on voltage and current ratings.
2. Measure encoder counts per revolution and establish the speed calculation.
3. Implement a fixed-period control loop and PWM output.
4. Tune the speed PID using step-response tests.
5. Add position control and direction handling if supported by the hardware.
6. Display setpoint, measured speed, PWM command and error.

## 5. Verification and validation plan

- [ ] Verify encoder direction and counts per revolution.
- [ ] Measure steady-state speed error at several setpoints.
- [ ] Apply a repeatable mechanical load and compare speed recovery.
- [ ] Record overshoot, settling time and steady-state error.
- [ ] Test direction reversal and emergency-stop behavior.

## 6. Expected deliverables

- Electrical wiring diagram
- Control block diagram
- Firmware
- PID tuning procedure
- Step-response plots
- Test table

## 7. Tools and equipment

ESP32, DC motor, incremental encoder, H-bridge driver, C/C++, oscilloscope or logic analyzer

## 8. Repository structure

```text
02-dc-motor-speed-position-control/
├── README.md
├── docs/          # Requirements, diagrams, calculations
├── design/        # Schematics, Simulink models, PLC/HMI design
├── firmware/      # Add your own embedded code, if applicable
├── tests/         # Test procedures and test records
└── results/       # Actual plots, measurements and screenshots
```

## 9. Project status

**Status: Project specification / planned implementation.**

This project specification does not assume any motor model, encoder resolution or PID gains. Those values must come from the selected hardware and measured tests.

Do not mark this project as completed until the design, implementation and tests have actually been carried out. Replace expected deliverables with your own verified evidence.

## Author

**Boutayna Zakari** · ENSAM Casablanca
