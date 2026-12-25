# Measurements and Instrumentation (PCEET205) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers measurement of power and energy, instrument transformers, and digital metering from the electronic multimeter through smart and bidirectional energy meters.
## Measurement of power
- Dynamometer wattmeter: a fixed current coil carries the load current and a movable voltage coil carries a current proportional to load voltage; deflection ∝ VI cos φ = active power.
- Connection: current coil in series with the load, voltage coil across it; compensation is needed because the voltage coil consumes power.
## Three-phase power (two-wattmeter method)
- Two wattmeters: current coils in two lines, voltage coils between those lines and the third line (balanced 3-wire load).
- Total power P = W₁ + W₂.
- Power factor: tan φ = √3 (W₁ − W₂)/(W₁ + W₂), then cos φ follows.
- At unity power factor W₁ = W₂; at 0.5 pf (φ = 60°) one wattmeter reads zero; beyond that one reads negative.
- Example: W₁ = 8 kW, W₂ = 4 kW → P = 12 kW, tan φ = √3(4/12) = 0.577, φ = 30°, pf = 0.866.
**Exam tip:** draw the phasors before applying the two-wattmeter formulas.
## Measurement of energy
- Induction energy meter: a rotating aluminium disc driven by an alternating field; torque ∝ VI cos φ = power, and disc revolutions count energy (meter constant in revolutions per kWh).
- Two-element energy meter: two driving elements for a three-phase three-wire load.
## Instrument transformers
- Current transformer (CT): primary in the line, secondary feeds ammeters and relays; ratio I_p/I_s = N_s/N_p.
- Potential transformer (PT): connected in parallel, steps voltage down.
- Used for range extension and isolation; rated burden and accuracy class matter.
## Digital meters
- Electronic multimeter: measures V, I and R using amplifiers, rectifiers and an ADC (description).
- Digital voltmeter (DVM): converts an analog input to a digital display via an ADC; high accuracy and resolution.
- Digital energy meter: electronic multiplication and accumulation of power.
- TOD (time-of-day) meter: registers consumption in time slots for tariff purposes.
- Smart meter: communicates readings remotely; supports prepayment and monitoring.
- Bidirectional meter: registers import and export energy, essential with rooftop solar.
## Quick self-check
1. Total power in the two-wattmeter method? W₁ + W₂.
2. What does a CT step down? Current (and it isolates the measuring circuit).
3. Why is a bidirectional meter needed? To bill both imported and exported (solar) energy.
