# Linear Integrated Circuits (ECT301) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies the op-amp to practical signal processing: negative-feedback configurations, mathematical operations (integration, differentiation, summing), instrumentation amplifiers, and nonlinear circuits such as comparators, Schmitt triggers, precision rectifiers and log amplifiers. The emphasis is on deriving the transfer function of each configuration and choosing component values for a given specification.

## Negative Feedback - Voltage Series and Voltage Shunt
- **Voltage-series feedback** (non-inverting configuration): input voltage is compared with a fraction of the output. `A_CL = 1 + R_f/R_1`, `R_in` is very high, `R_out` is low.
- **Voltage-shunt feedback** (inverting configuration): the feedback network samples the output voltage and returns a current to the input node. `A_CL = -R_f/R_1`, input resistance `≈ R_1`.
- Both reduce gain sensitivity, distortion and output resistance, and increase bandwidth by `(1+βA_OL)`.
- The loop gain `βA_OL` also sets the closed-loop bandwidth: `BW_CL = BW_OL (1+βA_OL)`.

**Exam tip:** Identify the feedback topology first (series/shunt at input, voltage/current at output) - it decides which of `R_in` and `R_out` is raised or lowered.

## Integrator and Differentiator Design
- **Integrator:** replace the feedback resistor with a capacitor. `v_o = -(1/RC) ∫ v_i dt`. Add a resistor in series with `C` to limit DC gain and a capacitor across `R_1` to control high-frequency noise.
- **Differentiator:** capacitor at input, resistor in feedback. `v_o = -RC dv_i/dt`. Add a small input resistor and a feedback capacitor to avoid noise amplification and instability.
- Design rules: choose `R` in the kilohm-to-hundred-kilohm range, set `RC` from the desired unity-gain frequency `f = 1/(2πRC)`, and keep the op-amp within its slew-rate limit.
- Practical integrators are used in analog computers, active filters and waveform generators.

## Instrumentation Amplifiers
- A three-op-amp instrumentation amplifier gives very high input impedance, high CMRR, and a gain set by a single resistor.
- First stage: two non-inverting buffers with a shared gain resistor `R_G`; second stage: a difference amplifier.
- `A = (1 + 2R_1/R_G)(R_3/R_2)`; the differential signal is amplified while the common mode is passed on and rejected by the final stage.
- Used for sensor bridges, ECG/EEG front ends and thermocouple measurement.

## Schmitt Triggers and Comparators
- A comparator compares `v_i` with a reference and saturates; an open-loop op-amp is the basic comparator.
- A **Schmitt trigger** adds positive feedback, producing hysteresis with upper and lower trip points `V_UT` and `V_LT`; this removes chatter on noisy inputs.
- The trip points are `±βV_sat`, where `β` is the feedback fraction at the non-inverting input; for a divider with `R_f` from the output and `R` to ground, `β = R/(R_f+R)`.
- Applications: zero-crossing detectors, signal squaring, level detectors.

## Precision Rectifiers - Half and Full Wave
- A diode alone has a 0.7 V drop, which ruins small-signal rectification; the op-amp-fed diode loop divides that error by the open-loop gain.
- **Half-wave:** during positive input the op-amp drives the diode on and the output follows; during negative input the diode is off and the output is zero (or held through a second diode).
- **Full-wave:** combine a half-wave stage with a summing stage, or use two op-amps and two diodes to rectify both halves.
- Limited by op-amp slew rate at high frequency; choose fast op-amps for wideband rectification.

## Log and Antilog Amplifiers
- A diode or transistor in the feedback path gives an exponential relationship: `v_o = -V_T ln(v_i/(I_s R))` for a diode-connected transistor.
- **Antilog:** exponential device at the input and a resistor in the feedback path; `v_o = -I_s R e^{v_i/V_T}`.
- Used for analog computation, dB conversion, and multiplying circuits; temperature compensation (matched transistor pair) is essential.
- Input must stay positive for the log circuit and within a safe current range.

## Summer and Voltage Follower Circuits
- **Inverting summer:** several input resistors into one virtual ground; `v_o = -R_f (v_1/R_1 + v_2/R_2 + ...)`.
- **Non-inverting summer:** scale and combine inputs at the non-inverting node, or use a difference amplifier.
- **Voltage follower:** `R_f = 0`, `R_1 = ∞` gives `A = 1`; it buffers high-impedance sources and drives loads with low output resistance.
- Averaging, level shifting, and weighted summing are direct applications.

## Quick self-check
1. What is the closed-loop gain of the non-inverting amplifier? - `1 + R_f/R_1`.
2. Which component turns an inverting amplifier into an integrator? - The feedback resistor is replaced by a capacitor (with a series resistor to limit DC gain).
3. Why does a Schmitt trigger need positive feedback? - It creates hysteresis so a noisy input produces a single clean transition.
