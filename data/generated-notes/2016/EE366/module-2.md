# Illumination Technology (EE366) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is the measurement side of lighting: the photometric quantities and units, the average candle-power figures used to characterise a lamp, the two basic laws that let us compute illuminance, graphical tools such as the polar curve, and the instruments used in a photometry laboratory. These definitions and laws reappear in every design calculation of Modules 3 and 4.

## Photometric quantities and units
- **Luminous flux (Φ)** - light power perceived by the eye, in lumens (lm).
- **Luminous intensity (I)** - flux per solid angle, in candela (cd = lm/sr).
- **Illuminance (E)** - flux incident per unit area, in lux (lx = lm/m²).
- **Luminance (L)** - intensity per projected area, in cd/m².
- **Luminous efficacy** - lm/W, comparing light output with electrical input.
- **Colour temperature** - the black-body temperature matching a lamp's chromaticity, in kelvin.
- **Candle power** - the older name for intensity expressed in candles; still used for lamp averages.

## MHCP, MSCP and MHSCP
Because the intensity of a real lamp varies with direction, average values are quoted. **MHCP** is the mean horizontal candle power, averaged around a horizontal circle. **MSCP** is the mean spherical candle power, equal to total flux divided by 4π, so Φ = 4π × MSCP. **MHSCP** averages over a hemisphere and suits downward-facing luminaires. Lamp efficiency is the ratio of emitted light to power consumed, and is one basis for choosing between lamp types.

## CIE 1931 colour space
The CIE 1931 chromaticity diagram represents every colour by coordinates x, y, z with x + y + z = 1. The spectral locus encloses all real colours, and the equal-energy white point lies near x = y = 1/3. Colour temperature and colour rendering are interpreted against this space.

## Laws of illumination
For a point source, the **inverse square law** gives E = I/d² at normal incidence, and **Lambert's cosine law** gives E = (I/d²) cos θ on a surface tilted by θ from normal.

*Example:* a 100 cd source at 3 m gives E = 100/9 ≈ 11.1 lx; at 60° from normal, E = 11.1 × 0.5 ≈ 5.6 lx. These laws are applied to room layouts, street lighting and flood lighting calculations.

## Polar curve and Rousseau's construction
The **polar curve** plots luminous intensity against angle in a plane around a luminaire, showing its distribution. From it, total flux and mean candle power can be found. **Rousseau's construction** is a graphical technique that converts the polar curve into an equivalent area, from which mean spherical candle power (and hence flux) is obtained without numerical integration - useful when only a drawn curve is available.

## Extended sources and measuring apparatus
For sources that are not points, luminance matters. A circular disc of luminance L subtending half-angle θ gives illuminance E = πL sin²θ on the surface below it; linear sources such as fluorescent tubes need integration along their length, and flat rectangular sources are handled by dividing them into strips or by utilisation factors. Instruments include the **goniophotometer** (intensity distribution versus angle), the **integrating sphere** (total flux), the **luxmeter** (illuminance) and the luminance meter.

## Quick self-check
1. **Relation between MSCP and flux?** Φ = 4π × MSCP.
2. **Illuminance at 2 m from a 50 cd point source?** E = 50/4 = 12.5 lx.
3. **What does an integrating sphere measure?** The total luminous flux of a lamp.
