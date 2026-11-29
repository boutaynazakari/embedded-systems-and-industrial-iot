# Li-ion Battery Monitoring and Protection Unit

**ESP8266 / ESP32 · Voltage · Current · Temperature · MOSFET Protection**

> Original engineering project concept and implementation plan.

## 1. Problem statement

A battery pack requires continuous monitoring and protection against electrical and thermal conditions outside its safe operating limits.

## 2. Objective

Develop a low-voltage battery monitoring prototype that measures pack parameters, displays status and drives a protection output when validated limits are exceeded.

## 3. Proposed system architecture

- Li-ion cell or low-voltage pack with a documented configuration
- Voltage sensing with an appropriately designed divider and input protection
- Current measurement using a shunt and suitable current-sense circuit
- Temperature measurement using an NTC sensor
- Microcontroller for acquisition, filtering and state supervision
- MOSFET-based disconnect stage and fault indication

## 4. Engineering work plan

1. Define the pack configuration and consult the cell manufacturer's limits.
2. Calculate and verify voltage-sensing scaling and measurement error.
3. Design current sensing and calibrate it against a reference meter.
4. Read the NTC and convert measurements to temperature.
5. Implement fault states, hysteresis and safe output behavior.
6. Test the protection logic using a current-limited bench supply and safe test conditions.

## 5. Verification and validation plan

- [ ] Compare voltage and current readings with calibrated instruments.
- [ ] Verify temperature measurement at multiple known points.
- [ ] Test overvoltage and undervoltage logic using a controlled simulator or bench supply.
- [ ] Verify overcurrent detection with a current-limited test setup.
- [ ] Confirm MOSFET disconnect behavior and fault recovery logic.

## 6. Expected deliverables

- Battery system block diagram
- Sensing calculations
- Schematic
- Firmware
- Calibration table
- Protection test report

## 7. Tools and equipment

ESP8266 or ESP32, voltage divider, shunt/current-sense amplifier, NTC, MOSFET stage, C/C++, bench supply and multimeter

## 8. Repository structure

```text
03-li-ion-battery-monitoring-protection/
├── README.md
├── docs/          # Requirements, diagrams, calculations
├── design/        # Schematics, Simulink models, PLC/HMI design
├── firmware/      # Add your own embedded code, if applicable
├── tests/         # Test procedures and test records
└── results/       # Actual plots, measurements and screenshots
```

## 9. Project status

**Status: Project specification / planned implementation.**

A prototype is not a certified BMS. Do not connect an unverified protection circuit to a high-energy battery pack. Cell configuration, thresholds and protection hardware must be engineered and validated before testing.

Do not mark this project as completed until the design, implementation and tests have actually been carried out. Replace expected deliverables with your own verified evidence.

## Author

**Boutayna Zakari** · ENSAM Casablanca
