# Linear Integrated Circuits (ECT301) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats signal generation, filtering and power regulation with op-amps. It covers sine oscillators (Wien bridge, RC phase shift), active filters, the state-variable filter, waveform generators, the 723 voltage regulator with its protection circuits, and astable/monostable multivibrators.

## Wien-Bridge and Phase-Shift Oscillators
- The **Wien-bridge oscillator** uses a lead-lag network with `f = 1/(2πRC)` when `R1=R2=R` and `C1=C2=C`; at that frequency the network attenuation is 1/3, so the amplifier must have gain 3.
- Stabilize the amplitude with a nonlinear element (lamp, diode network) or automatic gain control; otherwise the output clips or dies out.
- The **RC phase-shift oscillator** uses three RC sections of 60° each: `f = 1/(2πRC√6)` and the amplifier needs gain 29.
- Oscillation condition: Barkhausen criterion `|AB| = 1` and total loop phase 0° (or 360°).

**Exam tip:** State the Barkhausen criterion and calculate the required amplifier gain for the specific RC network - that is usually the first mark.

## Active Filters - First and Second Order LP/HP
- Active filters replace inductors with op-amps, so they are compact and tunable at low frequencies.
- First-order low-pass: `f_c = 1/(2πRC)`, roll-off -20 dB/decade; high-pass is obtained by swapping `R` and `C`.
- Second-order Sallen-Key low-pass: `f_c = 1/(2π√(R_1R_2C_1C_2))`, damping set by the gain and component ratios; roll-off -40 dB/decade.
- Quality factor `Q = f_c/BW`; Butterworth (`Q = 0.707`) is maximally flat, Chebyshev has ripple, Bessel has best phase response.
- Practical limits: op-amp gain-bandwidth product, capacitor tolerance, and limited Q at high frequency.

## Voltage Regulators - IC 723
- The 723 is a general-purpose linear regulator with a reference amplifier, error amplifier, series pass transistor and current-limiting circuitry.
- Output voltage is set by an external divider: `V_o = V_ref (R_1+R_2)/R_2` with `V_ref ≈ 7.15 V` (or use the 6.2 V zener option by strapping).
- It can deliver about 150 mA without an external pass transistor; add one for higher current.
- The error amplifier compares the divided output with the reference and drives the pass device to hold regulation.

## State-Variable Filters
- A state-variable filter built from three op-amps simultaneously provides low-pass, high-pass and band-pass outputs.
- It is based on an analog integrator loop: block diagram = summing amplifier → integrator → integrator → feedback.
- `f_o = 1/(2πRC)` and `Q = R_2/R_1` (component names depend on the textbook implementation); `Q` and `f_o` tune almost independently.
- Advantage: simultaneous multiple outputs and excellent stability; used in audio equalizers and instrumentation.

## Waveform Generators - Triangular and Sawtooth
- A Schmitt trigger followed by an integrator produces a square wave at the Schmitt output and a triangular wave at the integrator output.
- Frequency `f = R_3/(4 R_1 R_2 C)` for a typical triangle-square generator; adjust by varying `R` or `C`.
- Replace the integrator's input with a controlled current source (or reset it with a transistor) to obtain a sawtooth.
- Amplitude is set by the Schmitt trigger thresholds; duty cycle can be varied by changing charge and discharge paths.

## Short-Circuit and Fold-back Protection
- **Short-circuit protection:** sense the output current across a small resistor and limit the pass transistor's base drive when `V_sense` exceeds `V_BE(on)`.
- **Fold-back protection:** arrange the current-limit point to fall as the output voltage falls, so the short-circuit current is much smaller than the maximum rated current, reducing pass-transistor dissipation.
- The 723 includes a current-limiting transistor and a current-limit sensing pin; external resistors set the limit.
- Thermal shutdown and safe-area limits complement the electronic protection.

## Astable and Monostable Multivibrators
- An **astable** multivibrator has no stable state and oscillates continuously; with an op-amp, a Schmitt trigger plus RC feedback gives a square wave with `T = 2RC ln((1+β)/(1-β))`, where `β = R_1/(R_1+R_2)`.
- A **monostable** has one stable state; a trigger pulse produces a single output pulse of width `T = RC ln(1/(1-β))`, then it returns to rest.
- Multivibrators are used for clocks, pulse generation, and time delays; the 555 timer implements both (see Module 4).

## Quick self-check
1. What amplifier gain does a Wien-bridge oscillator need at `f = 1/(2πRC)`? - About 3.
2. What is the roll-off of a second-order active low-pass filter? - -40 dB/decade.
3. How does fold-back protection differ from simple current limiting? - The current limit falls as the output voltage drops, reducing short-circuit dissipation.
