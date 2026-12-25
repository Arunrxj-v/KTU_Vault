# Design Of Machine Elements (RAT302) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 3 covers threaded fasteners, bolted connections with gaskets, welded joints and power screws.

## Threaded joints

A screw thread is defined by pitch, lead, major and minor diameters, flank angle and form; multi-start threads give a larger lead for the same pitch.

**Past KTU question:** Explain the various terms associated with screw threads with a neat sketch.

**Past KTU question:** What are the merits and demerits of threaded joints?

- Merits: easy assembly, clamping force, standard sizes, adjustability.
- Demerits: thread-root stress concentration, vibration loosening, fatigue, damaged threads.

## Bolted joints and gaskets

For preload Fi and external load P, the bolt load is Pb = Fi + P·kb/(kb + km).

**Past KTU question:** A bolt carries a tensile load of 8 kN and a tightening load of 3 kN; allowable tensile stress 120 MPa with a soft copper gasket. Find its size.

Total bolt load ≈ 8 + 3 = 11 kN (a gasket reduces member stiffness, so most of the external load goes into the bolt). Required core area Ac = 11000/120 = 91.7 mm², giving a core diameter of about 10.8 mm, so choose M14 (or the next standard size, depending on the thread table).

**Past KTU question:** The cylinder head of a steam engine is held by 10 bolts with a soft copper gasket; steam pressure 0.8 MPa, effective cylinder diameter 250 mm, bolt stress not to exceed 90 MPa. Find the bolt size.

Steam force = pπD²/4 ≈ 39.3 kN, i.e. 3.93 kN per bolt. Gasket preload raises the design load (often 1.2–2×); then Ac = Pb/90 and choose a standard size.

**Past KTU question:** For the eccentrically loaded bracket with M20 bolts, calculate the stress, limited to 90 MPa.

Resolve the load into direct shear at the bolt-group centroid plus a moment P·e; the maximum vector sum τdirect + τmoment occurs at the farthest bolt.

## Welded joints

**Past KTU question:** Give any three advantages and disadvantages of welded joints.

- Advantages: no holes, lighter, leak-proof, strong, fewer parts.
- Disadvantages: distortion, residual stress, hard inspection, no dismantling, skilled labour needed.

For a fillet weld of throat 0.707h and length L, τ = P/(0.707hL); for eccentric loads combine P/A with the torsional stress M·r/J.

**Past KTU question:** A Tee joint with transverse fillet welds under eccentric load: P = 100 kN, a = 100 mm, h = 10 mm, b = 25 mm, L = 500 mm. Find bending, shear and resultant stresses.

Bending uses the weld group's section modulus, shear its area, and the resultant is the vector sum at the critical point.

**Past KTU question:** A bracket carries 10 kN; find the weld size if the allowable shear stress is 80 MPa.

**Past KTU question:** A 60 mm shaft is welded to a flat plate with 12 mm fillet welds; maximum shear stress 75 MPa. Find the maximum torque sustainable.

Treat the weld as a thin ring: J ≈ 2πr³t with r = 30 mm and t = 0.707 × 12 mm, then T = τJ/r.

## Power screws and gasketed joints

**Past KTU question:** Write short notes on gasketed joints and power screws.

A gasket seals the joint; its low stiffness makes the bolt carry most of the pressure load. A power screw converts rotary motion to linear motion (screw jack, press, machine slide). The torque to raise load W is

T = W·dm/2 · (μsecα + tanλ)/(1 − μsecα·tanλ),

where dm is the mean diameter, λ the helix angle and α the flank angle. Efficiency η = W·l/(2πT) and the screw is checked for torsion, compression and buckling.

**Exam tip:** State whether the gasket is soft (bolt takes most of the load) or hard; it changes the answer.

## Quick self-check

1. Why is a soft gasket used? Answer: to seal the joint; it also makes the bolt carry more load.
2. Fillet weld shear stress? Answer: τ = P/(0.707hL).
3. Power-screw efficiency? Answer: η = W·l/(2πT).
