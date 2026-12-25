# Design Of Machine Elements (RAT302) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 2 deals with fatigue failure and shaft design. It explains how fluctuating stresses cause failure below the yield point, how the endurance limit is modified for real components, and how shafts are sized for combined bending and torsion.

## Fatigue failure

Fatigue is progressive failure under repeated or fluctuating stress, often starting at a stress concentration. The fracture surface usually shows a smooth crack-initiation zone and a rough final fracture zone.

**Past KTU question:** Give any three factors that can be considered to avoid fatigue failure.

- Reduce stress concentration with generous fillets, gradual section changes and no sharp undercuts.
- Choose a material with a high endurance limit and a good surface finish; use shot peening or surface hardening.
- Keep the working stress amplitude below the corrected endurance limit and avoid corrosive environments.
- Use proper fits, lubrication and alignment to reduce fretting and wear.

## S-N curve and endurance limit

An S-N diagram plots stress amplitude against the number of cycles to failure on log-log axes. For steels the curve becomes horizontal beyond about 10⁶–10⁷ cycles; this plateau is the endurance limit Se. The corrected endurance limit is

Se = ka·kb·kc·kd·ke·Se′

where ka is the surface factor, kb the size factor, kc the load factor, kd the temperature factor and ke the reliability factor. For fluctuating stress, use the Goodman relation:

1/n = σa/Se + σm/Sut.

## Types of shafts

**Past KTU question:** Explain any three types of shafts with examples.

- Transmission shaft: carries power between machines, e.g. a line shaft or counter shaft.
- Machine shaft: an integral part of a machine, e.g. a crankshaft or camshaft.
- Axle: supports rotating parts without transmitting torque, e.g. a railway wheel axle.
- Flexible shaft: transmits motion along a curved path, e.g. a speedometer cable.
- Hollow shaft: used where stiffness with low weight matters, e.g. drive tubes.

## Shaft design under combined loading

For a shaft carrying bending moment M and torque T, the equivalent torque and bending moment are

Te = √(M² + T²),  Me = ½[M + √(M² + T²)],

and the diameter for allowable shear stress τ is d = (16Te/(πτ))^(1/3).

**Past KTU question:** A mild steel shaft transmits 75 kW at 200 rpm with allowable shear stress 50 MPa. Find the diameter.

T = 60P/(2πN) = 60 × 75000/(2π × 200) = 3581 N·m. Then d³ = 16T/(πτ) = 16 × 3581/(π × 50 × 10⁶) = 3.65 × 10⁻⁴ m³, giving d ≈ 71.4 mm; choose 75 mm.

**Past KTU question:** A transmission shaft with a pulley midway between bearings has bending moment varying from 200 to 600 N·m and torque from 70 to 200 N·m; Fe 400 (Sut = 540 MPa, Sy = 400 MPa), corrected endurance strength 200 MPa, factor of safety 2. Determine the diameter.

Split bending and torsion into mean and alternating parts, convert torsion to equivalent bending, then apply Goodman with n = 2. The result is typically 35–45 mm; also check static yielding.

## Stress concentration

A change of section raises the local stress by Kt, read from charts for the fillet radius and d/D ratio. The fatigue notch factor is Kf = 1 + q(Kt − 1), where q is the notch sensitivity. A generous fillet keeps Kt low, but brittle cast iron still needs a higher factor of safety.

**Exam tip:** Show the mean/alternating split and the Goodman equation before substituting numbers; method marks are usually greater than the final arithmetic.

## Quick self-check

1. Why does fatigue occur below the yield stress? Answer: repeated local plastic strain at a stress raiser initiates and grows a crack.
2. What does the size factor account for? Answer: the reduced endurance limit of larger sections due to a larger highly stressed volume and more defects.
3. Give the equivalent torque formula. Answer: Te = √(M² + T²).
