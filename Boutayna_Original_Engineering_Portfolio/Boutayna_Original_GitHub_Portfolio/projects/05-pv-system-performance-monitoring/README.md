# Photovoltaic System Sizing and Performance Monitoring

**MATLAB/Simulink · Electrical Engineering · PV · Energy Yield**

> Original engineering project concept and implementation plan.

## 1. Problem statement

A photovoltaic installation must be sized against a defined load profile and its energy production must be evaluated under changing irradiance and temperature.

## 2. Objective

Model a grid-connected or stand-alone PV scenario, estimate energy production and compare generated energy with a representative load profile.

## 3. Proposed system architecture

- PV module and array parameter model
- Irradiance and temperature input profiles
- DC/DC conversion stage where included in the selected scope
- Inverter or simplified AC interface model
- Load profile and energy balance calculation
- Performance indicators: energy yield, capacity factor and performance ratio where data permits

## 4. Engineering work plan

1. Choose a PV module from a manufacturer datasheet.
2. Define site assumptions and irradiance/temperature profiles.
3. Calculate series/parallel configuration and nominal installed power.
4. Build the PV array and conversion model in Simulink.
5. Simulate daily and annual energy production using documented profiles.
6. Compare production with the load and discuss limitations.

## 5. Verification and validation plan

- [ ] Check nominal array power against the datasheet conditions.
- [ ] Run simulations at different irradiance levels.
- [ ] Run simulations at different module temperatures.
- [ ] Check energy balance and units.
- [ ] Compare simulated output with an independent sizing calculation.

## 6. Expected deliverables

- Sizing note
- Simulink model
- Parameter table
- Energy production plots
- Load-versus-generation analysis
- Technical report

## 7. Tools and equipment

MATLAB/Simulink, PV module datasheet, irradiance and temperature data, spreadsheet for cross-checking

## 8. Repository structure

```text
05-pv-system-performance-monitoring/
├── README.md
├── docs/          # Requirements, diagrams, calculations
├── design/        # Schematics, Simulink models, PLC/HMI design
├── firmware/      # Add your own embedded code, if applicable
├── tests/         # Test procedures and test records
└── results/       # Actual plots, measurements and screenshots
```

## 9. Project status

**Status: Project specification / planned implementation.**

The results depend on site, weather data, module choice and model assumptions. Clearly distinguish simulated estimates from measured installation data.

Do not mark this project as completed until the design, implementation and tests have actually been carried out. Replace expected deliverables with your own verified evidence.

## Author

**Boutayna Zakari** · ENSAM Casablanca
