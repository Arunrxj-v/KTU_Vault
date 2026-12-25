# DC MACHINES & TRANSFORMERS (EE205) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the single-phase transformer: construction and EMF equation, ideal and practical behaviour, equivalent circuit and voltage regulation, losses and maximum efficiency, and the standard tests - polarity, open-circuit, short-circuit and Sumpner's - including separation of losses.

## Construction, principle and EMF equation
A transformer transfers power between two windings by mutual induction at constant frequency.
- Core-type or shell-type laminated cores reduce eddy-current loss; windings are concentric or sandwiched.
- EMF equation: E = 4.44 f N φm (rms), where φm is the peak flux and N the number of turns.
- Turns ratio a = E1/E2 = N1/N2; an ideal transformer has no losses and no leakage.
**Exam tip:** The 4.44 factor comes from the sinusoidal waveform average - never omit it in numericals.

## Ideal and practical transformer: no-load and on-load operation
- Ideal transformer: no winding resistance, no leakage, no core loss and infinite permeability.
- On no load the primary draws a magnetising current Im (in phase with flux) and a loss component Iw (in phase with voltage); no-load power ≈ core loss.
- On load I1 = I0 + I2/a (phasor), and the secondary terminal voltage changes with the load.
- Phasor diagrams differ for resistive, lagging and leading loads.
**Exam tip:** For leading loads regulation can be negative (terminal voltage rises) - mention this when asked.

## Equivalent circuit and voltage regulation
- Referred to the secondary: E2 = V2 + I2(R02 + jX02), where R02 = R2 + R1/a² and X02 = X2 + X1/a².
- Approximate regulation: %VR = (I2R02cos φ ± I2X02sin φ)/V2 × 100, with + for lagging and − for leading loads.
- Exact regulation: %VR = (V20 - V2)/V2 × 100 at the same input voltage.
**Exam tip:** Regulation measures how constant the secondary voltage is from no load to full load - lower is better.

## Losses, efficiency and maximum efficiency
- Core (iron) loss = hysteresis + eddy-current loss, constant at a given voltage and frequency.
- Copper loss = I²R, varies with load and is measured by the short-circuit test.
- Efficiency η = V2I2cos φ/(V2I2cos φ + Pi + Pcu).
- Maximum efficiency occurs when copper loss equals iron loss (Pcu = Pi), at a load fraction √(Pi/Pcu,full-load).
**Exam tip:** All-day efficiency, used for distribution transformers, weights efficiencies over the daily load cycle - see Module 4.

## Testing: polarity, OC, SC, Sumpner's and separation of losses
- **Polarity test:** determines additive or subtractive polarity before paralleling.
- **OC (no-load) test:** rated voltage on one side with the other open - gives core loss and the magnetising branch (Im, Iw).
- **SC test:** reduced voltage with the other side shorted - gives copper loss and equivalent series impedance.
- **Sumpner's (back-to-back) test:** two identical transformers loaded against each other - measures total losses without a real load.
- **Separation of losses:** OC tests at different excitations separate hysteresis loss (∝ f, V) from eddy-current loss (∝ V²).
**Exam tip:** OC and SC tests essentially split the losses - always state which test gives which.

## Quick self-check
1. What is the EMF equation of a transformer? - E = 4.44 f N φm (rms).
2. Which test gives core loss and which gives copper loss? - The OC test gives core loss; the SC test gives copper loss.
3. When is transformer efficiency maximum? - When copper loss equals iron loss.
