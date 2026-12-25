# SENSORS AND TRANSDUCERS (RAT312) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the three classical passive transducer families - resistive, capacitive and inductive - that convert displacement, strain, pressure and other mechanical inputs into electrical parameter changes. Emphasis is on construction, sensitivity, error sources and the LVDT, the most widely used displacement transducer.

## Resistive (potentiometric) transducers
A resistance element is arranged so that a wiper moves with the measurand, changing the resistance between the wiper and one end. **Forms:** translational and rotational potentiometers, wire-wound or film types. **Materials:** resistance wire (constantan, nichrome) or conductive plastic film. **Resolution** is limited by the winding pitch or film grain; **accuracy** depends on linearity of the winding; **sensitivity** is the change in output voltage per unit displacement. Potentiometers are simple, cheap and give a large output, but suffer from wiper wear, finite resolution, loading errors and limited frequency response.

## Strain gauges
A strain gauge uses the change of resistance of a conductor when it is strained: R = ρL/A, so both length and cross-section change. The **gauge factor** is
  GF = (ΔR/R) / (ΔL/L) = 1 + 2ν + (Δρ/ρ)/(ΔL/L)
where ν is Poisson's ratio; the last term is the piezoresistive contribution. **Types:** wire, foil, semiconductor. **Materials:** constantan (general), karma (high temperature), silicon (semiconductor gauges). **Design considerations:** gauge length, self-heating, bonding adhesive, lead wires. Resistance also changes with temperature, so **temperature compensation** (dummy gauge, bridge completion, self-compensation) is essential. **Rosettes** are three gauges at 45° or 60° used to find principal strains: ε1, ε2 from the measured strains.

**Exam tip:** The derivation GF = 1 + 2ν + (dρ/ρ)/ε is a favourite 9-mark question; state each step.

## Capacitive transducers
Capacitance C = εA/d, so any change of plate distance d, effective area A or dielectric constant ε can be measured:
- **Variable distance, parallel plate:** C ∝ 1/d; highly sensitive for small gaps but nonlinear.
- **Variable area, parallel plate:** C ∝ A; linear with displacement.
- **Serrated plate/teeth type:** fringing field between intermeshed teeth gives a linear variation with displacement and better usable range.
- **Cylindrical type:** coaxial cylinders; area varies with axial displacement.
- **Variable dielectric constant:** moving a dielectric slab between the plates, or sensing moisture, thickness or liquid level.

Sensitivity is dC/dx; for the variable-gap type it equals -εA/d², which shows why small gaps give high sensitivity but a narrow linear range. Capacitive sensors have high input impedance, require AC excitation and shielding, and suit small, non-contacting measurements.

## Inductive transducers
- **Mutual-inductance change type:** a movable core changes the coupling between primary and secondary windings, changing the induced secondary voltage.
- **Transformer action type:** the primary is excited and the secondary output depends on core position (the LVDT is the important case).

## LVDT (Linear Variable Differential Transformer)
**Construction:** a primary winding in the middle, two identical secondaries on either side, and a movable soft-iron core inside a non-magnetic former.
**Principle:** the secondaries are connected in series opposition, so the output is V1 - V2. At the **null position** the core is centred, the fluxes are equal and output is zero; displacement towards one side increases one secondary and decreases the other. The output magnitude is proportional to displacement and the phase reverses past null, which indicates direction.

**Input-output relationship:** for small displacements the output is approximately linear, e = K·x; the I/O curve is typically linear within ±5 mm around null, then saturates. Advantages: infinite resolution, no wear (non-contacting core), high accuracy and sensitivity, and a phase-sensitive output. Disadvantages: needs AC excitation and demodulation, is sensitive to stray fields and core material, and has a limited linear range.

## Quick self-check
1. **Why is temperature compensation needed in strain gauges?** Because apparent strain arises from thermal expansion and the temperature coefficient of resistance; a dummy gauge or self-compensated gauge cancels it.
2. **What is the null position of an LVDT?** The core position giving zero output, where the two secondary voltages are equal and opposite.
3. **State the capacitance formula and one way to make a linear capacitive sensor.** C = εA/d; varying the area A (or using a serrated plate) keeps C linear with displacement.
