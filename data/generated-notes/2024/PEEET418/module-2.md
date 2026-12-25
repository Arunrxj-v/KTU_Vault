# Illumination Technology (PEEET418) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats photometry: the definitions and units of light, lamp characteristics such as MHCP and efficiency, the CIE colour space, the laws of illumination with numerical problems, polar curves and Rousseau's construction, luminance calculations for different source shapes, and the instruments used to measure light.

## Definitions and units
- Luminous flux (Φ): the total light emitted, in lumens (lm).
- Luminous intensity (I): flux per unit solid angle, in candela (cd); I = dΦ/dω.
- Illuminance (E): flux incident on a surface, in lux (lm/m²); E = dΦ/dA.
- Luminance (L): intensity per unit projected area, in cd/m² (nit); L = I/(A cos θ).
- Luminous efficacy: lm/W, the efficiency of a source.
- Colour temperature: the temperature of a black body whose colour matches the source (K).
- Candle power: luminous intensity expressed in candela.

**Exam tip:** Know the units and the formula linking each quantity - a very common short-answer set.

## Mean spherical and horizontal candle power
- MSCP = total flux / 4π - average intensity over the full sphere.
- MHCP - average intensity in the horizontal plane from the polar curve.
- MHSCP - average intensity over a hemisphere, for upward/downward flux split.
- Lamp efficiency = total flux / input power (lm/W).

**Exam tip:** MSCP = Φ/4π is worth memorising; substitute into flux computations.

## CIE 1931 colour space
- The CIE 1931 chromaticity diagram plots colour as (x, y) from tristimulus values (X, Y, Z), with Y representing luminance.
- The spectral locus bounds all visible colours; white points lie in the centre - black-body locus for warm/cool white.
- Used to specify lamp colour and compute colour rendering.

**Exam tip:** Sketch the horseshoe diagram and mark warm white (≈3000 K) and daylight (≈6500 K).

## Laws of illumination
- Inverse square law: for a point source on a perpendicular surface, E = I/d².
- Lambert's cosine law: at an angle θ to the normal, E = (I cos θ)/d².
- Combined: E = I cos θ / d².

Numerical example: a 200 cd source 3 m above a table gives E = 200/9 ≈ 22.2 lux directly below. At 4 m along the table (cos θ = 3/5, d = 5 m), E = 200 × 0.6/25 = 4.8 lux.

**Exam tip:** Always resolve the distance: d is the slant distance, and θ is measured from the normal.

## Polar curve and Rousseau's construction
- A polar curve plots luminous intensity against angle around a lamp, revealing its distribution.
- Rousseau's construction: draw a circle to scale, plot the polar curve inside, and compute zonal flux as Φ = (mean candle power in the zone) × solid angle - converting the polar curve into average intensity per zone.

**Exam tip:** Explain the steps of Rousseau's construction and why it estimates zonal flux from a polar diagram.

## Luminance and illuminance for source shapes
- Linear source (fluorescent tube): a line of uniform luminance; integrate along its length or use photometric tables.
- Round source (disc lamp): a circular luminous area; use the subtended solid angle.
- Flat source (rectangular panel): uniform luminance; illuminance from the projected solid angle.

For all shapes, E ≈ L × Ω_projected, where L is luminance and Ω the projected solid angle.

**Exam tip:** The general relation E = L·Ω is the key; state it before substituting.

## Measuring apparatus
- Goniophotometer: measures intensity distribution at all angles - produces polar curves.
- Integrating sphere (Ulbrich sphere): measures total flux by capturing all light and comparing with a standard lamp.
- Luxmeter: a photocell calibrated to measure illuminance at a point.

**Exam tip:** Match each instrument to the quantity it measures: flux (sphere), intensity/distribution (goniophotometer), illuminance (luxmeter).

## Quick self-check
1. State the inverse square law. One-line: E = I/d² for a point source perpendicular to the surface.
2. What is MSCP? One-line: Total flux divided by 4π, the mean intensity over the sphere.
3. Which instrument measures total luminous flux? One-line: The integrating sphere.
