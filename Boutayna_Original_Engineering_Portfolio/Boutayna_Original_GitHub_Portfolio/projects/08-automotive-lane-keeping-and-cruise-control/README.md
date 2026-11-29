# Automotive Longitudinal and Lateral Control Simulation

**MATLAB/Simulink · Cruise Control · Stanley Lane Keeping · Vehicle Dynamics**

> Original engineering project concept and implementation plan.

## 1. Problem statement

Driver-assistance functions combine longitudinal speed regulation and lateral path tracking, each with different dynamics and validation scenarios.

## 2. Objective

Create two simulation studies: a cruise-control loop for speed tracking and a Stanley-based lateral controller for lane/path following.

## 3. Proposed system architecture

- Longitudinal vehicle model with speed reference and disturbance
- Cruise-control controller and actuator model
- Vehicle kinematic bicycle model for lateral motion
- Reference path and cross-track/heading error calculation
- Stanley steering controller
- Scopes for speed error, lateral error, heading error and steering command

## 4. Engineering work plan

1. Define the vehicle model assumptions and parameter units.
2. Build the cruise-control plant and speed controller.
3. Test speed tracking under reference changes and grade/load disturbances.
4. Build a kinematic bicycle model and reference path.
5. Implement the Stanley steering law with documented parameters.
6. Run lane/path tracking scenarios and evaluate lateral error.

## 5. Verification and validation plan

- [ ] Measure cruise-control overshoot and settling time.
- [ ] Test speed tracking with a step change in reference.
- [ ] Test path tracking on straight and curved paths.
- [ ] Compare lateral error at different speeds.
- [ ] Test steering saturation and low-speed behavior.

## 6. Expected deliverables

- Vehicle model assumptions
- Simulink block diagrams
- Controller equations
- Scenario definitions
- Tracking plots
- Validation report

## 7. Tools and equipment

MATLAB/Simulink, Vehicle Dynamics Blockset if available, scripted scenarios and plotting

## 8. Repository structure

```text
08-automotive-lane-keeping-and-cruise-control/
├── README.md
├── docs/          # Requirements, diagrams, calculations
├── design/        # Schematics, Simulink models, PLC/HMI design
├── firmware/      # Add your own embedded code, if applicable
├── tests/         # Test procedures and test records
└── results/       # Actual plots, measurements and screenshots
```

## 9. Project status

**Status: Project specification / planned implementation.**

The simulation is educational and does not represent a safety-certified ADAS controller. State all model assumptions and do not claim road validation.

Do not mark this project as completed until the design, implementation and tests have actually been carried out. Replace expected deliverables with your own verified evidence.

## Author

**Boutayna Zakari** · ENSAM Casablanca
