# Illumination Technology (EET463) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the quantitative language of lighting: photometric quantities and units, mean candle power, the CIE colour space, and the laws of illumination. It then applies them graphically through polar curves and Rousseau's construction, extends them to extended sources, and closes with light-measuring instruments. Numerical problems are highly examinable.

## Photometric quantities and units
**Definition:** Photometry measures light as the eye perceives it, with units derived from the candela.
- **Luminous flux (Phi):** total light output, in **lumen (lm)**.
- **Luminous intensity (I):** flux per solid angle, in **candela (cd)**; `I = Phi/omega`.
- **Illuminance (E):** flux per unit area, in **lux**; `E = Phi/A` (1 lux = 1 lm/m^2).
- **Luminance (L):** intensity per unit projected area, in **cd/m^2** - perceived brightness.
- **Luminous efficacy:** lm/W; **colour temperature:** K; **candle power:** intensity in cd.

**Example:** 1200 lm over a full sphere gives 1200/(4 pi) = 95.5 cd.

**Exam tip:** 1 lm/sr = 1 cd and 1 lm/m^2 = 1 lx; mixing lux with luminance is the commonest error.

## Mean candle power and lamp efficiency
**Definition:** Mean candle power is the average intensity over a chosen solid angle.
- **MHCP:** mean horizontal candle power, `total flux / 4 pi` for a uniform source.
- **MSCP:** mean spherical candle power, eye-weighted over the whole sphere.
- **MHSCP:** mean hemispherical candle power, `downward flux / 2 pi` - the useful value for street lighting.
- **Lamp efficiency:** luminous flux / electrical input (lm/W).

**Exam tip:** compute MHSCP from downward flux only.

## CIE 1931 colour space
**Definition:** A chromaticity diagram plotting every colour independent of luminance.
- Coordinates `x = X/(X+Y+Z)`, `y = Y/(X+Y+Z)`, `z = 1 - x - y`.
- Real colours lie inside the horseshoe spectral locus; the black-body locus crosses it.
- Equal-energy white is near x = 0.333, y = 0.333. It underlies CRI, LED binning and colour tolerances.

## Laws of illumination
**Definition:** The inverse-square and Lambert's cosine laws give point-source illuminance.
- **Inverse-square:** `E = I/d^2` at normal incidence.
- **Cosine law:** `E = I cos(theta)/d^2` on a tilted surface.
- Assumptions: point source, no reflection or absorption.

**Worked example:** 200 cd at 3 m gives `E = 200/9 = 22.2 lux`; at 60 degrees, `E = 200 x 0.5/9 = 11.1 lux`.

**Application:** sizing poles, floodlight towers and task lights, and checking mounting heights.

**Exam tip:** use the straight-line distance, then multiply by cos of the angle to the normal.

## Polar curve and Rousseau's construction
**Definition:** A polar curve plots luminaire intensity against angle, usually per 1000 lm.
- Measured with a photometer or goniophotometer in several vertical planes (C0-C180, C90-C270).
- **Rousseau's construction:** superimpose the polar curve on a cosine-law grid to find the flux intercepted by a surface element, then `E = intercepted flux / area`.
- It handles extended luminaires where the point-source laws fail.

**Exam tip:** explain the construction steps rather than attempting a full-scale drawing.

## Illumination from linear, round and flat sources
**Definition:** Extended sources are integrated from the point-source law over their area.
- **Linear source:** for a line of intensity I at height h, `E = (I/2h)(sin a1 + sin a2)` along the length.
- **Round source:** on axis, `E = pi L sin^2(theta)`, with `sin(theta) = r/sqrt(r^2 + h^2)`.
- **Flat source:** sum `L dA cos(theta)/d^2` over elements - the basis of the lumen method and software.
- At large distance all reduce to `E = I/d^2`.

**Exam tip:** remember `E = pi L sin^2(theta)` for a disc; at theta = 90 degrees it gives pi L.

## Measuring apparatus
**Definition:** Instruments using eye-corrected photodetectors.
- **Goniophotometer:** rotates lamp/detector to measure intensity distribution and integrate total flux.
- **Integrating sphere:** hollow white sphere with shielded photocell; measures total flux.
- **Luxmeter:** cosine-corrected photocell with digital readout; measures illuminance.

**Exam tip:** match instrument to quantity - flux (sphere), distribution (goniophotometer), lux (luxmeter).

## Quick self-check
1. **State the two laws of illumination.** `E = I/d^2` normally and `E = I cos(theta)/d^2` for a tilted surface.
2. **Illuminance vs luminance?** Illuminance is incident flux per area (lux); luminance is intensity per projected area (cd/m^2) as seen by the eye.
3. **Which instrument measures total flux?** The integrating sphere.
