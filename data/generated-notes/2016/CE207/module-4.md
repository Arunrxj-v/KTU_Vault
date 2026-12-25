# Surveying (CE207) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
The theodolite is the classical instrument for precise angular measurement. This module covers its use, traversing, triangulation networks (including satellite stations and intervisibility), and the astronomical terms used for meridian determination.

## Theodolite
A theodolite measures horizontal and vertical angles with a telescope mounted on a graduated horizontal circle and a vertical circle. Types: transit (vernier, optical) and electronic/digital.

Temporary adjustments: setting the instrument over the station (plumb), levelling (foot screws) and focusing (parallax elimination).

**Measurement of a horizontal angle:** set up and level the instrument at O; with the left face, sight A and read the circles; turn to B and read again - the difference is the angle. Repeat on the right face; the mean eliminates instrument errors such as collimation error.

The repetition method accumulates the angle several times to reduce reading error.

**Past KTU question:** Procedure for horizontal angle measurement with a theodolite.

## Theodolite traversing
A traverse is a series of connected lines whose lengths and directions are measured. Open traverses are checked against known points; closed traverses by closure. The angular error is distributed, then latitudes and departures are adjusted (Bowditch or transit method) to close the traverse.

## Triangulation
Triangulation fixes points by measuring a base line and the angles of triangles. It is economical for large areas and gives good accuracy.
- Classification: primary (large), secondary and tertiary networks.
- Figures: chain of triangles, chain of quadrilaterals, central polygon and braced quadrilateral.
- **Station selection**: intervisibility, stable ground, strong well-shaped triangles (angles 30°-120°, near equilateral), accessibility and suitability for observations.

**Past KTU question:** Factors influencing selection of stations in triangulation; various triangulation figures.

- **Strength of figure**: a measure of how errors propagate through the network; it depends on the shapes of the triangles, the number of observed directions and the number of conditions imposed. The best figures have well-conditioned triangles and direct routes for computing sides.

**Past KTU question:** Explain strength of figure and reduction to centre.

- **Satellite station**: when the main station is inaccessible (a spire, a hilltop signal), observations are made at an eccentric point S and **reduced to centre** by a correction. For a direction from S to an object O: δ = (d sin θ / D) radians = 206265 d sin θ / D seconds, where d = eccentric distance, θ = angle at S between the true station and O, and D = distance from the true station to O.

## Intervisibility and signal height
Two stations may not be mutually visible if intervening ground rises or the earth's curvature intervenes. The line-of-sight height at a point C (distance d1 from A, total D) is hA + (hB - hA) d1/D, and a signal of height s at B raises it at C by s d1/D. For 2 m clearance:

hB_required = hA + (h_groundC + 2 - hA) × D / d1.

For long lines subtract the combined curvature and refraction correction (≈ 0.0673 D² m).

Example: A = 100 m, B = 104 m, ground at C = 103 m, d1 = 600 m of D = 1000 m: hB = 100 + (103 + 2 - 100) × 1000/600 = 108.33 m, so the signal must be 4.33 m.

**Past KTU question:** Minimum height of signal at B for intervisibility.

## Astronomical terms
- **Zenith**: the point of the celestial sphere directly overhead.
- **Visible horizon**: the boundary between earth and sky as seen.
- **Vertical circle**: a great circle through the zenith and nadir.
- **Celestial sphere**: the imaginary sphere on which heavenly bodies appear.
- **Hour angle**: the angle measured westward from the meridian to the body's circle.
- **Altitude**: the vertical angle of a body above the horizon.
- **Azimuth**: the horizontal angle from the meridian to the body.
- **Declination**: the angular distance of a body from the celestial equator.
- **Right ascension**: the angular distance measured eastward along the equator from the vernal equinox.

**Past KTU question:** Define zenith, visible horizon, vertical circle, celestial sphere, hour angle, altitude, azimuth, declination and right ascension.

## Quick self-check
1. **What is a satellite station?** An eccentric observation point near an inaccessible main station, whose angles are reduced to the main station.
2. **Why are well-conditioned triangles preferred?** They reduce error propagation (strength of figure).
3. **Define hour angle.** The westward angle from the meridian to the celestial body.
