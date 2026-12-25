# Electrical Technology (EE209) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Transformers transfer electrical energy between circuits at the same frequency by mutual induction. This module covers construction, the emf equation, the ideal-transformer model and the practical ideas of regulation and kVA rating.

## Construction and working principle

A single-phase transformer has two windings on a common magnetic core: the primary (input) and the secondary (output).

- Core type: windings surround the limbs; shell type: the core surrounds the windings.
- Laminated silicon-steel core reduces eddy-current and hysteresis losses.
- Alternating primary current produces an alternating mutual flux, which induces emf in both windings by Faraday's law.
- No electrical connection exists between the windings - only magnetic coupling.

**Past KTU question:** Explain the construction and working principle of a single-phase transformer.

## Emf equation

From Faraday's law, the rms induced emf in a winding of N turns is E = 4.44 f Φ_m N (with Φ_m the maximum flux in Wb).

- Derivation: average emf per turn = 4fΦ_m; form factor of a sine wave = 1.11; product gives 4.44fΦ_m per turn.
- Therefore E_1/E_2 = N_1/N_2 = K, the transformation ratio.
- For an ideal transformer, V_1/V_2 ≈ N_1/N_2 and I_1/I_2 ≈ N_2/N_1.

**Past KTU question:** Derive an expression for induced emf in a transformer in terms of frequency, turns and flux.

**Exam tip:** Remember 4.44 = 1.11 × 4 - examiners often ask where the constant comes from.

## Ideal transformer and phasor diagram

An ideal transformer has no winding resistance, no leakage reactance, no core loss and infinite permeability.

- Properties: voltage ratio equals turns ratio; input VA equals output VA; the core flux is common to both windings.
- Phasor diagram: the flux Φ is the reference; E_1 and E_2 lag Φ by 90°. With a resistive load, I_2 is in phase with E_2, and I_1 = I_0 - I_2' (primary current is load component plus no-load current).
- In a practical transformer, I_0 has a magnetising component in phase with Φ and a loss component in phase with the supply voltage.

**Past KTU question:** Narrate the properties of an ideal transformer and sketch its phasor diagram.

## Voltage regulation and kVA rating

Voltage regulation compares no-load and full-load secondary voltage at the same primary voltage:

% Regulation = (V_2(no-load) - V_2(full-load)) / V_2(full-load) × 100

A small (even negative) value is desirable; it depends on load power factor and the equivalent impedance.

Transformers are rated in kVA because their losses depend on voltage (core loss) and current (copper loss), not on the phase angle between them - the permissible temperature rise is set by the magnitude of voltage and current, so kW rating would be ambiguous.

**Past KTU question:** What do you mean by voltage regulation of a transformer? Why is the transformer rated in kVA?

## Losses and efficiency

- Core (iron) loss: hysteresis + eddy current, constant with load.
- Copper loss: I²R, varies with load squared.
- Maximum efficiency occurs when copper loss equals core loss.

## Quick self-check

1. Write the emf equation. - E = 4.44 f Φ_m N.
2. Turns ratio 10:1 with 230 V primary - secondary? - 23 V.
3. Why kVA rating? - Losses depend on V and I magnitudes, independent of load pf.
