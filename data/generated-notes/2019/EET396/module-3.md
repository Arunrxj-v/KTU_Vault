# Analysis Of Power Electronic Circuits (EET396) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
DC-DC converters (choppers) change one DC voltage level into another by pulse-width modulation. This module analyses the buck, boost and buck-boost topologies in continuous conduction, introduces switching-mode operation, and surveys applications from battery chargers to motor drives.

## Principles of chopper operation
- A switch turns the input on and off at frequency fs with duty ratio D = ton/T.
- With an inductor to store energy and a diode to provide a freewheeling path, the average output is controlled by D.
- Two operating modes: continuous conduction (CCM) and discontinuous conduction (DCM).

## Buck converter (step-down)
- Average output: Vo = D·Vs.
- Inductor volt-second balance: (Vs − Vo)D = Vo(1 − D).
- Current ripple ΔIL = Vo(1 − D)/(fs·L); the capacitor smooths the output voltage.
- The switch and diode block a maximum voltage of Vs.

**Exam tip:** Draw the on-state and off-state subcircuits - volt-second balance then gives Vo/Vs in one line.

## Boost converter (step-up)
- Vo = Vs/(1 − D).
- Energy is stored in the inductor while the switch is on and delivered to the output through the diode when it is off.
- Input current is continuous; output current is pulsed, so a large output capacitor is needed.

## Buck-boost and other converters
- Buck-boost: Vo = −Vs·D/(1 − D) (inverting).
- Cuk and SEPIC converters provide capacitive energy transfer.
- Isolated variants: flyback, forward and bridge, using transformers for isolation and multiple outputs.

## Applications and control
- Battery chargers, PV maximum-power-point converters, DC motor drives, switch-mode power supplies and electric vehicles.
- Voltage-mode and current-mode PWM control; the compensator sets stability and transient response.
- Efficiency = Po/Pin; losses come from switch conduction and switching, inductor copper and core, and capacitor ESR.

## Control of DC-DC converters
- Voltage-mode control compares the output with a reference and sets D through a compensator.
- Current-mode control adds an inner inductor-current loop for faster response and current limiting.

## Quick self-check
1. Buck output at D = 0.4 and Vs = 24 V? - 9.6 V.
2. Boost output at D = 0.5? - Vo = 2Vs.
3. What is CCM? - The inductor current stays above zero throughout the switching period.
