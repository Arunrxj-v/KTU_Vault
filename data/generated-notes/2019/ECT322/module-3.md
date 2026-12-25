# POWER ELECTRONICS (ECT322) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Inverters convert DC into AC, and the way the switches are driven determines the harmonic content of the output. This module surveys inverter topologies, analyzes push-pull, half-bridge and full-bridge driven inverters, extends the discussion to three-phase inverters, and introduces pulse width modulation as the basic control idea.

## Inverter Topologies
Classification:
- By output waveform: square wave, quasi-square wave, PWM, multilevel.
- By source: voltage-source inverter (VSI, stiff DC voltage) or current-source inverter (CSI, stiff DC current).
- By phase: single-phase (half-bridge, full-bridge, push-pull) or three-phase.
- By commutation: line commutated, load commutated or self commutated.

Voltage-source inverters dominate in motor drives and UPSs. The switches (IGBTs/MOSFETs) are paired with antiparallel diodes to handle reactive current.

## Push-Pull Driven Inverter
- Two switches drive a centre-tapped transformer primary alternately, producing AC at the secondary.
- Each switch blocks 2·Vin (its own half winding plus the other half) - a key limitation.
- Core saturation is a risk if the two halves are not perfectly balanced, so flux balancing matters.
- The output is a square wave of amplitude n·Vin.

## Half-Bridge Inverter
- Two switches plus two DC-split capacitors (each Vdc/2), with the load between the midpoint of the switches and the midpoint of the capacitors.
- The output voltage alternates between +Vdc/2 and −Vdc/2: a two-level square wave with peak Vdc/2.
- Each switch blocks Vdc (not 2 Vdc as in the push-pull) - a real advantage.
- The split capacitors carry the load current.

## Full-Bridge (H-Bridge) Inverter
- Four switches in two legs, with the load between the leg midpoints.
- The output alternates between +Vdc and −Vdc, giving twice the peak output of the half-bridge for the same Vdc.
- Two switching schemes:
  - **Square wave (bipolar):** diagonal pairs switch together - odd harmonics with 1/n amplitude, and a fundamental of 4Vdc/π peak.
  - **Unipolar PWM:** each leg switches independently - a better harmonic spectrum, with harmonics at 2f and its multiples.
- "Shoot-through" occurs if both switches of one leg conduct at once, so dead time is inserted.

**Exam tip:** The fundamental RMS of a full-bridge square wave is (2√2/π)Vdc ≈ 0.9 Vdc; a half-bridge gives half of that.

## Three-Phase Inverter
- Six switches in three legs; the output line voltages take the levels ±Vdc and 0.
- **180° conduction:** three switches on at a time, each conducting for 180°. Line-to-line voltages are six-step; the phase (star) voltage is a six-step waveform with peak (2/3)Vdc.
- **120° conduction:** each switch conducts 120°; an alternative scheme with different switching states.
- Harmonics: line voltages lack the triplen harmonics, which is why a three-phase output is cleaner than three combined single-phase outputs.
- The standard choice for three-phase induction motor drives.

## Basic Concept of Pulse Width Modulation
Instead of a fixed square wave, fast switching chops the waveform so that the *average* over each switching period follows the desired reference:

- A reference (modulating) sine of amplitude Vm is compared with a triangular carrier of amplitude Vc.
- The duty cycle of each switching cycle equals the instantaneous reference, so the fundamental of the output equals the desired sine while the harmonics are pushed to the switching frequency (and easily filtered by the load inductance).
- **Modulation index:** m = Vm/Vc. For m ≤ 1 (linear region) the fundamental output of a full bridge is approximately m·Vdc.
- Overmodulation (m > 1) raises the fundamental but creates low-frequency harmonics.
- Variants: bipolar/unipolar, sinusoidal PWM, space-vector PWM (better DC utilization), hysteresis and delta modulation.
- Figures of merit: harmonic distortion factor, THD, and switching loss (a higher switching frequency gives a cleaner output but more loss).

**Exam tip:** The RMS fundamental in the linear SPWM region and the explanation of why PWM reduces harmonic distortion are the two most probable questions.

## Quick self-check
1. *What voltage does each switch block in a half-bridge inverter?* - Vdc (the full DC bus), while the output swings ±Vdc/2.
2. *Why is unipolar PWM better than bipolar for a full bridge?* - Its harmonic spectrum is centred at 2f, so the output ripple is easier to filter.
3. *What is the modulation index?* - m = Vm/Vc, the ratio of the reference amplitude to the carrier amplitude.
