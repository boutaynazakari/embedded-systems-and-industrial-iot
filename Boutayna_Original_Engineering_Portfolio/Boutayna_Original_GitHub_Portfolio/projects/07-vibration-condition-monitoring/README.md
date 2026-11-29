# Vibration-Based Condition Monitoring for Rotating Machinery

**ESP32 · MPU6050 · Signal Processing · Threshold-Based Diagnostics**

> Original engineering project concept and implementation plan.

## 1. Problem statement

Maintenance teams need a simple way to observe vibration trends and identify abnormal operating conditions on rotating equipment.

## 2. Objective

Build a vibration data acquisition prototype that computes time-domain indicators and flags conditions that exceed experimentally established thresholds. This project uses signal processing and rule-based thresholds, not AI.

## 3. Proposed system architecture

- MPU6050 accelerometer mounted on a test rig
- ESP32 for sampling and data transmission
- Sampling and timestamping procedure
- Python script for filtering and signal visualization
- RMS and peak-to-peak indicators over fixed windows
- Threshold-based warning state and event log

## 4. Engineering work plan

1. Define sensor orientation, mounting method and sampling rate.
2. Acquire baseline vibration data under repeatable conditions.
3. Compute RMS and peak-to-peak values over fixed windows.
4. Visualize time signals and frequency spectra where sampling permits.
5. Set warning thresholds from baseline and controlled test cases.
6. Compare repeated measurements and document limitations.

## 5. Verification and validation plan

- [ ] Check sensor readings at rest and under known orientation changes.
- [ ] Repeat baseline measurements to assess variability.
- [ ] Compare normal and controlled abnormal test conditions.
- [ ] Check data loss and timestamp consistency.
- [ ] Verify threshold activation and recovery.

## 6. Expected deliverables

- Sensor mounting diagram
- Acquisition firmware
- Python analysis notebook
- Baseline plots
- Threshold definition
- Test report

## 7. Tools and equipment

ESP32, MPU6050, Python, NumPy, Matplotlib, serial communication

## 8. Repository structure

```text
07-vibration-condition-monitoring/
├── README.md
├── docs/          # Requirements, diagrams, calculations
├── design/        # Schematics, Simulink models, PLC/HMI design
├── firmware/      # Add your own embedded code, if applicable
├── tests/         # Test procedures and test records
└── results/       # Actual plots, measurements and screenshots
```

## 9. Project status

**Status: Project specification / planned implementation.**

This is condition monitoring with signal processing and fixed thresholds, not machine-learning-based fault prediction. Do not claim diagnosis of specific faults without validated experiments.

Do not mark this project as completed until the design, implementation and tests have actually been carried out. Replace expected deliverables with your own verified evidence.

## Author

**Boutayna Zakari** · ENSAM Casablanca
