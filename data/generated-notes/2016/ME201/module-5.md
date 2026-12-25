# Mechanics of Solids (ME201) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Deflection limits are often as important as strength limits in beam design, while columns must be checked against buckling rather than mere yielding. This module covers beam deflection by integration, superposition of standard results, and the stability of columns using Euler and Rankine theories.

## Double integration method
For a beam with flexural rigidity EI, the elastic curve satisfies EI y″ = M(x). Integrating twice gives slope and deflection; the constants are found from end conditions.

**Past KTU question:** Explain the double integration method to find the deflection of a cantilever carrying a uniformly distributed load over its entire length.

- M(x) = −w(L − x)²/2 measured from the free end.
- EI y′ = −w(L − x)³/6 + C₁; EI y = w(L − x)⁴/24 + C₂.
- Applying fixed-end conditions gives maximum deflection δ = wL⁴/(8EI) at the free end.

**Exam tip:** Use Macaulay's method when the moment expression changes between segments - it keeps a single equation and the constants stay manageable.

## Deflection by superposition
**Past KTU question:** Explain the principle of superposition.

The principle states that for a linear elastic system the response to several loads is the sum of the responses to each load acting separately. It requires linear material behaviour, small deformations and independent loading, which is why it works for beam deflections but not after yielding or buckling.

Standard results can be added for separate loads:

- Simply supported beam, central point load P: δ = PL³/(48EI).
- Simply supported beam, UDL w: δ = 5wL⁴/(384EI).
- Cantilever, end load P: δ = PL³/(3EI); cantilever, UDL: δ = wL⁴/(8EI).

**Past KTU question:** A simply supported beam of span 8 m carries a 60 kN point load 3 m from the left support and a UDL of 30 kN/m over the entire length. Calculate the deflection under the point load (E = 2×10⁵ N/mm², I = 80×10⁶ mm⁴).

- For the point load at distance a from the left: δ = Pa²b²/(3EIL) at the load point, with b = L − a.
- For the UDL: δ = wx(L³ − 2Lx² + x³)/(24EI) at x = a.
- Add the two values (superposition is valid in the linear elastic range).

**Exam tip:** Check the units - E in N/mm² and I in mm⁴ give deflection in mm when the loads are in N.

## Euler buckling of columns
Euler's load for a pin-ended column: P_e = π²EI/L². For other end conditions use the effective length L_e:

- Both ends pinned: L_e = L.
- Both ends fixed: L_e = L/2, so P_e = 4π²EI/L².
- One fixed, one free: L_e = 2L.
- One fixed, one pinned: L_e = L/√2.

**Past KTU question:** Derive Euler's crippling load for a column with both ends fixed.

- Solve EI y″ + Py = 0 with the slope and deflection zero at both ends; the first buckling mode gives P = 4π²EI/L².

**Exam tip:** Slenderness ratio λ = L_e/k determines whether Euler theory is valid (λ large); otherwise use Rankine.

## Rankine-Gordon formula
For intermediate columns:

P = σ_c A / [1 + a(L_e/k)²]

where σ_c is crushing stress, A the area, k = √(I/A) the radius of gyration and a = σ_c/(π²E) an empirical constant. The reciprocal formula 1/P = 1/P_e + 1/P_c interpolates between Euler and crushing.

**Past KTU question:** A 4 m long hollow circular column is fixed at both ends. Its internal diameter is 0.8 times the external diameter. It must carry a safe load of 250 kN with a factor of safety of 5. Take yield stress 550 MN/m² and a = 1/1600. Determine the minimum diameter.

- Required crippling load = 5 × 250 = 1250 kN.
- Express A and k in terms of D, then solve P = σ_c A/[1 + a(L_e/k)²] for D.

**Past KTU question:** A tubular column pinned at both ends has given outer and inner diameters and a length of 2100 mm. Compare the crippling loads given by Euler's and Rankine's formulae (E = 204 GPa, yield strength 310 MPa, a = 1/7500).

- Euler: P_e = π²EI/L²; Rankine: P = σ_c A/[1 + a(L/k)²].
- Euler is larger for a slender column; Rankine is more conservative at lower slenderness.

## Quick self-check
1. Formula for a cantilever UDL maximum deflection? - wL⁴/(8EI).
2. Euler load for a fixed-fixed column? - 4π²EI/L².
3. What is the slenderness ratio? - L_e/k, the effective length divided by the radius of gyration.
