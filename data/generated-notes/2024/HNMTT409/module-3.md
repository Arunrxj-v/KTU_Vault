# Micro Mechatronic Systems (HNMTT409) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Actuators convert electrical energy into motion at micro scale. This module compares electrostatic, thermal, piezoelectric and magnetic actuation.

## Electrostatic Actuation
Parallel-plate force is epsilon A V^2 / (2 d^2), pulling the plates together.
- Pull-in instability occurs when displacement exceeds one third of the initial gap.
- Comb drives produce a force roughly independent of displacement and are used in resonators and mirrors.
- Advantages: fast, low power and CMOS compatible; drawbacks: high voltage, limited force and stiction.
- Hysteresis and charging effects complicate control.
- The energy method gives force as the derivative of stored energy with respect to displacement.

## Thermal Actuation
Thermal expansion generates large force.
- Bimorph actuators bend two materials with different expansion coefficients.
- Hot-arm and V-shaped (chevron) actuators give in-plane motion with millisecond time constants.
- Advantages: large force and deflection at low voltage; drawbacks: high power, slow and temperature-sensitive.
- Heat dissipation and fatigue limit lifetime.
- Thermal actuators suit applications where large force matters more than speed or efficiency.

## Piezoelectric and Magnetic Actuation
These offer different performance trade-offs.
- Piezoelectric materials (PZT, AlN) strain under voltage, giving fast, high-force, low-displacement actuation, used in micropumps, ultrasonic transducers and inkjets.
- Magnetostatic and Lorentz-force actuators need coils or external fields but give large deflection.
- Shape-memory micro-actuators exploit phase transformation for large strain but limited bandwidth.
- The choice depends on force, displacement, speed, voltage and process compatibility.
- Hysteresis in PZT calls for charge or current drive with closed-loop control.

## Actuator Performance Metrics
Comparison uses common figures of merit.
- Force per unit area and displacement range define mechanical capability.
- Bandwidth and resonant frequency determine speed; the quality factor affects ringing.
- Power efficiency, drive voltage and reliability (cycles to failure) complete the picture.
- Micro-robotics and optical switching illustrate demanding multi-metric requirements.
- Energy density per cycle and cycling life often decide whether an actuator fits an application.

## Quick self-check
1. **When does electrostatic pull-in occur?** When displacement exceeds one third of the initial gap.
2. **Why are thermal micro-actuators slow?** Their time constants are set by heat diffusion, typically milliseconds.
3. **Which actuation suits ultrasonic transducers?** Piezoelectric actuation.
