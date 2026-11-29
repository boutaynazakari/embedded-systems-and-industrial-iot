# Smart Industrial Energy Monitoring System

**IoT · Electrical Measurements · Modbus RTU · Energy Dashboard**

> Original engineering project concept and implementation plan.

## 1. Problem statement

Industrial teams need a clear view of electrical consumption and operating conditions to identify abnormal usage and improve energy awareness.

## 2. Objective

Design a modular monitoring system that collects electrical measurements from a Modbus energy meter, transfers them through an ESP32 gateway and presents time-stamped values on a local dashboard.

## 3. Proposed system architecture

- Three-phase energy meter with Modbus RTU / RS485 interface
- ESP32 gateway with isolated RS485 transceiver
- Local data logger and communication status supervision
- Dashboard displaying voltage, current, active power, power factor and energy
- Alarm thresholds for configurable electrical operating limits

## 4. Engineering work plan

1. Define the measurement list, Modbus register map and polling period.
2. Design the RS485 wiring, termination and grounding approach.
3. Implement serial communication and register decoding on the gateway.
4. Store timestamped measurements and handle communication loss.
5. Build a dashboard with trends, daily energy totals and alarm history.

## 5. Verification and validation plan

- [ ] Compare meter readings with a reference instrument.
- [ ] Verify correct decoding of signed and scaled registers.
- [ ] Disconnect RS485 and verify communication-loss detection.
- [ ] Check data continuity after gateway restart.
- [ ] Verify alarm activation and reset at configured thresholds.

## 6. Expected deliverables

- System block diagram
- Modbus register table
- Wiring diagram
- Gateway firmware
- Dashboard screenshots
- Measurement validation report

## 7. Tools and equipment

ESP32, RS485 transceiver, Modbus energy meter, C/C++, Python, MQTT or HTTP (select one), local database and dashboard

## 8. Repository structure

```text
01-smart-industrial-energy-monitor/
├── README.md
├── docs/          # Requirements, diagrams, calculations
├── design/        # Schematics, Simulink models, PLC/HMI design
├── firmware/      # Add your own embedded code, if applicable
├── tests/         # Test procedures and test records
└── results/       # Actual plots, measurements and screenshots
```

## 9. Project status

**Status: Project specification / planned implementation.**

This is an original project specification. The hardware, firmware and measurements must be implemented and validated before claiming the system is completed.

Do not mark this project as completed until the design, implementation and tests have actually been carried out. Replace expected deliverables with your own verified evidence.

## Author

**Boutayna Zakari** · ENSAM Casablanca
