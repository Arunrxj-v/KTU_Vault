# Analog And Digital Electronics (MRT203) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Oscillators generate periodic signals without an external input by combining an amplifier with positive feedback. This module covers the conditions for oscillation, LC and RC oscillator circuits, the astable multivibrator, voltage-controlled oscillators and the phase-locked loop.

## Barkhausen criteria and essential conditions
**Past KTU question:** Give a short note on Barkhausen criteria.

**Past KTU question:** Mention the essential conditions satisfied by an oscillator circuit.

For sustained sinusoidal oscillation the loop gain must satisfy:
- **|Aβ| = 1** (magnitude condition) - exactly unity in steady state, slightly greater than one at start-up.
- **∠Aβ = 0° or 360°** (phase condition) - the total phase shift around the loop is an integral multiple of 360°.

Practical oscillators need a non-linear gain-limiting mechanism (or active AGC) so the amplitude settles instead of growing without bound. Start-up requires |Aβ| > 1 with noise providing the initial excitation.

## LC tank circuit
**Past KTU question:** How tank circuits aid in oscillations?

- An inductor and capacitor exchange energy: electrical energy in the capacitor field becomes magnetic energy in the inductor and back again. Resistance losses are the damping; the amplifier replaces them.
- Resonant frequency **f₀ = 1/(2π√(LC))**.
- **Quality factor Q = ω₀L/R** (or 1/(ω₀CR)) measures the sharpness of resonance; high Q means less damping and a purer sine.

## Colpitts oscillator
**Past KTU question:** Discuss the operation of Colpitts Oscillator with the help of a circuit diagram. Compare Class A with Class B amplifiers. (Class A/B comparison is covered in Module 4.)

- Uses a tank circuit with **two capacitors in series** (C1, C2) across one inductor L.
- The transistor amplifier (CE) provides 180° phase shift; the capacitive divider feeds back a fraction of the output with the remaining 180°, satisfying Barkhausen.
- Frequency: **f = 1/(2π√(L C_T))**, where **C_T = C1C2/(C1 + C2)**.
- Advantages: good frequency stability, simple, single inductor. Hartley is the dual (tapped inductor, single capacitor).

## RC phase-shift oscillator
**Past KTU question:** With a neat sketch explain the working of RC phase shift oscillator and derive the expression for frequency of oscillation.

- Three identical RC high-pass sections each give < 90° (60° at the oscillation frequency), totalling 180°; a CE amplifier adds another 180° → 360°.
- For three identical sections with R and C, the oscillation frequency is **f = 1/(2πRC√6)** and the amplifier must have gain at least **29**.
- Advantages: pure sine at low frequencies; disadvantage: frequency depends on component values and is hard to tune.

## Astable multivibrator
**Past KTU question:** Give a short note on astable multivibrator.

- Two cross-coupled transistors with capacitive coupling - no stable state, so it switches continuously, producing a **square/rectangular wave**.
- Period **T ≈ 0.69(R_B1C1 + R_B2C2)**; duty cycle set by the resistor values.
- Applications: clock generation, flashing lights, square-wave testing. The monostable and bistable are the other two multivibrator types.

## VCO and PLL
**Past KTU question:** Discuss the importance of VCO.

**Past KTU question:** With an appropriate block diagram, describe the operation of a PLL and explain any one practical application.

**Past KTU question:** Define Lock range and Capture range.

**Past KTU question:** List the applications of PLL. Explain frequency multiplication using PLL with neat sketches.

- **VCO:** an oscillator whose frequency is proportional to a control voltage, f = f₀ + Kv·Vc. It is the heart of the PLL, FM modulators, function generators and frequency synthesisers.
- **PLL:** phase detector (compares input and VCO phase) → loop filter → VCO. The error voltage drives the VCO until phases match.
- **Lock range:** the frequency band over which the PLL remains locked once locked (wide).
- **Capture range:** the band over which it can acquire lock from unlocked state (narrower, limited by the filter).
- Applications: FM demodulation, frequency synthesis/multiplication, clock recovery, motor speed control.
- **Frequency multiplication:** insert a divide-by-N counter between VCO and phase detector; in lock, f_VCO = N × f_ref, so the output is N times the reference.

## Quick self-check
1. **State the Barkhausen conditions.** - Loop gain magnitude 1 and total loop phase shift 0° (or 360°).
2. **Why is the capture range smaller than the lock range?** - Acquisition requires the filtered error voltage to pull the VCO over a larger frequency error; once locked the loop tracks a wider range.
3. **What is the frequency of a Colpitts oscillator?** - f = 1/(2π√(L C_T)) with C_T = C1C2/(C1+C2).
