# Analysis Of Power Converters (HNEET409) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Rectifiers convert AC to DC, and phase control makes the output adjustable. This module covers single- and three-phase topologies and their performance indices.

## Uncontrolled Rectifiers
Diode rectifiers are the simplest AC-DC stage.
- Single-phase half-wave gives V_dc = V_m / pi; the full-wave bridge gives V_dc = 2 V_m / pi.
- Ripple factor r = sqrt((V_rms / V_dc)^2 - 1); form factor is V_rms / V_dc.
- A capacitor filter raises V_dc toward V_m but concentrates current pulses.
- The peak inverse voltage of a bridge diode is V_m, while a centre-tap circuit exposes each diode to 2 V_m.
- Three-phase rectifiers give six-pulse output with much lower ripple.

## Controlled Rectifiers
Replacing diodes with thyristors allows phase control of the average voltage.
- Single-phase half-wave: V_dc = (V_m / 2 pi)(1 + cos alpha).
- Single-phase full-wave bridge: V_dc = (2 V_m / pi) cos alpha.
- Three-phase full bridge: V_dc = (3 sqrt 3 V_m / pi) cos alpha, about 2.34 times the phase RMS voltage.
- Output becomes discontinuous at large firing angles for light loads; the load current decides the mode.
- When alpha exceeds 90 degrees and the load can supply energy, the converter operates as an inverter with negative average voltage.

## Performance Parameters and Power Factor
Converter quality is judged by several indices.
- Input current THD, displacement factor cos phi, and total power factor PF = (I_1,rms / I_rms) cos phi.
- Transformer utilisation factor compares DC output power with the transformer VA rating.
- Ripple factor and form factor describe the output quality.
- Phase control at reduced voltage inherently lowers the power factor, a standard exam discussion point.

## Source Inductance and Commutation
Real supplies have inductance that prevents instantaneous current transfer.
- During overlap both incoming and outgoing devices conduct, reducing the mean output voltage.
- For a single-phase bridge, cos alpha - cos(alpha + u) = 2 omega L_s I_d / V_m.
- Voltage regulation includes the source-inductance drop, and the input current becomes more sinusoidal but displaced.
- Protection uses snubbers and di/dt limiting inductors.

## Quick self-check
1. **Average output of a single-phase fully controlled bridge?** (2 V_m / pi) cos alpha.
2. **What causes overlap?** Source inductance preventing instantaneous current commutation.
3. **How is total power factor defined?** (I_1,rms / I_rms) cos phi.
