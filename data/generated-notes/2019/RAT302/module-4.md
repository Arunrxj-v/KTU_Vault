# Design Of Machine Elements (RAT302) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 4 treats two elastic machine elements: springs, which store energy and control force, and belts, which transmit power over distance. Both are chosen from catalogues as well as designed from first principles.

## Spring terminology

**Past KTU question:** Define compressed length, solid length and free length in relation to springs.

- Free length Lf: the length of the spring with no load applied.
- Solid length Ls: the length when all coils are touching, Ls = n·d (n active coils, wire diameter d).
- Compressed length: the length under a given working load, L = Lf − δ.
- Spring index C = D/d (mean coil diameter over wire diameter); deflection δ = 8FD³n/(Gd⁴) = 8FC³n/(Gd).

The spring rate is k = F/δ = Gd/(8C³n).

## Helical spring design

**Past KTU question:** Design a helical compression spring for a maximum load of 950 N and deflection 20 mm; permissible shear stress 400 N/mm², G = 0.85 × 10⁵ N/mm², spring index 16.

The Wahl factor corrects for direct shear and curvature:

Kw = (4C − 1)/(4C − 4) + 0.615/C

For C = 16, Kw ≈ 1.09. Then d² = 8·Kw·F·C/(π·τ) gives the wire diameter, n = Gdδ/(8FC³) gives the number of active coils, and D = C·d. Finally check the solid length and the clearance between coils: Ls = n·d, and Lf = Ls + δmax + clearance.

**Past KTU question:** Design a valve spring for a petrol engine: spring length 40 mm (valve open), 50 mm (closed), loads 40 N and 25 N, shear stress 40 MPa, G = 84 GPa.

The load difference 15 N over 10 mm sets the rate k = 1.5 N/mm. Using the Wahl-corrected shear formula and a chosen spring index, solve for wire diameter and active coils, then check that the solid length is less than the open length.

## Spring materials

**Past KTU question:** What are the properties of spring material?

High tensile strength and endurance limit, good resilience, low creep, resistance to fatigue and corrosion, and good formability. Common materials are patented and cold-drawn carbon steel, oil-tempered steel, chrome-vanadium steel, chrome-silicon steel and stainless steel for corrosive service.

## Belt drives

**Past KTU question:** Give any three advantages and disadvantages of a V-belt over a flat belt.

- V-belt advantages: high power capacity in a small space, less slip, shorter centre distance, quiet running, easy multiple-belt arrangement.
- V-belt disadvantages: higher cost per unit length, requires grooved pulleys, less suitable for very long centres, lower speed limit than flat belts.
- Flat belt advantages: simple pulleys, works with large centre distances, can run on both sides.

Power transmitted by a belt: P = (T1 − T2)·v, with the ratio T1/T2 = e^(μθ) for a flat belt (θ in radians) and T1/T2 = e^(μθ/sinβ) for a V-belt with groove angle 2β.

**Past KTU question:** Select a V-belt drive for a 15 kW, 2880 rpm motor driving a centrifugal pump at about 2400 rpm, 18 hours per day, centre distance about 400 mm, driving pulley pitch diameter 125 mm.

Speed ratio = 2880/2400 = 1.2, so the driven pulley is about 150 mm. The design power is the motor power times a service factor for 18 h/day (about 1.1–1.2). Use the V-belt charts for the section, then compute the belt length L = 2C + π(D+d)/2 + (D−d)²/(4C), correct the power per belt, and find the number of belts.

**Exam tip:** Always apply a service factor and check the belt speed v = πdN/60 against the section limit.

## Quick self-check

1. Write the spring deflection formula. Answer: δ = 8FC³n/(Gd).
2. What does the Wahl factor correct? Answer: direct shear and coil curvature effects in the wire.
3. State the V-belt tension ratio. Answer: T1/T2 = e^(μθ/sinβ).
