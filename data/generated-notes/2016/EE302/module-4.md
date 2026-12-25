# ELECTROMAGNETICS (EE302) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies wave theory to transmission lines. It develops the line equations and their parameters, defines characteristic impedance, reflection coefficient and VSWR, and shows how the Smith chart simplifies impedance and matching calculations. Transmission-line concepts are essential in RF, microwave and high-speed digital design.

## Uniform Lossless Transmission Line and Line Parameters
A uniform transmission line has distributed parameters per unit length: R (Ω/m), L (H/m), G (S/m), C (F/m).
- For a lossless line R = G = 0, leaving only L and C.
- The telegrapher's equations describe voltage and current along the line.
- Common lines: coaxial cable, two-wire line, microstrip.

## Transmission Line Equations and Solutions
From ∂v/∂z = −L∂i/∂t and ∂i/∂z = −C∂v/∂t (lossless):
- Wave equation: ∂²v/∂z² = LC∂²v/∂t².
- Solution: v(z,t) = V⁺e^(−jβz) + V⁻e^(+jβz), forward plus backward waves.
- i(z,t) = (V⁺/Z0)e^(−jβz) − (V⁻/Z0)e^(+jβz).

**Exam tip:** Be able to derive the line equations from an incremental equivalent circuit.

## Propagation Constant, Wavelength, Phase and Group Velocity
- Propagation constant γ = √((R + jωL)(G + jωC)) = α + jβ.
- For a lossless line: α = 0 and β = ω√(LC).
- Wavelength λ = 2π/β; phase velocity vp = ω/β = 1/√(LC).
- Group velocity vg = dω/dβ; on a lossless line vg = vp.

## Characteristic Impedance
Characteristic impedance is the ratio of forward voltage to forward current: Z0 = √((R + jωL)/(G + jωC)).
- Lossless line: Z0 = √(L/C), purely real.
- Coaxial cable: Z0 = (1/2π)√(μ/ε) ln(b/a).
- Z0 depends only on line geometry and material, not on length.

## Input Impedance
The input impedance of a line of length l terminated in ZL is Zin = Z0(ZL + jZ0 tan βl)/(Z0 + jZL tan βl).
- A short-circuited line looks inductive or capacitive depending on length.
- A quarter-wave line (l = λ/4) transforms Zin = Z0²/ZL (an impedance inverter).
- A half-wave line repeats the load impedance.

**Exam tip:** Remember the λ/4 and λ/2 special cases; they are frequently asked.

## Reflection Coefficient and VSWR
- Load reflection coefficient: ΓL = (ZL − Z0)/(ZL + Z0), and Γ(z) = ΓLe^(−j2βz).
- VSWR = (1 + |Γ|)/(1 − |Γ|), ranging from 1 (matched) to ∞ (total reflection).
- Return loss = −20 log|Γ| dB.
- Voltage maxima occur where the reflected wave is in phase with the forward wave.

## Transmission Line as Circuit Elements
- A short-circuited stub presents reactance jZ0 tan βl: inductive for 0 < l < λ/4, capacitive for λ/4 < l < λ/2.
- An open-circuited stub presents reactance −jZ0 cot βl.
- A shorted λ/4 line behaves as a parallel resonant circuit; a λ/2 line as a series resonant circuit.
- Stubs are used for impedance matching and filter design.

## Development of the Smith Chart
The Smith chart is a graphical tool plotting the normalized impedance z = r + jx in the Γ plane.
- Constant-resistance circles and constant-reactance arcs fill the unit circle |Γ| ≤ 1.
- The centre represents a matched load (z = 1); the outer circle is |Γ| = 1.
- It maps the infinite right-half impedance plane into a finite circle, and also carries scales for angle, wavelength and VSWR.

## Calculation of Line Impedance and VSWR Using the Smith Chart
Procedure:
1. Plot the normalized load impedance zL = ZL/Z0.
2. Move along the constant-VSWR circle by the electrical length 2βl toward the generator (clockwise).
3. Read the resulting normalized input impedance.
4. Read VSWR where the circle crosses the real axis; |Γ| is the radial distance from the centre.
5. For matching, find the length where the impedance is real and add a stub of the required susceptance.

**Exam tip:** Full credit usually requires the construction steps, not just the final reading.

## Quick self-check
1. Give Z0 for a lossless line. → Z0 = √(L/C).
2. What is the VSWR for a matched load? → 1.
3. What does a quarter-wave line do to a load impedance? → It inverts it: Zin = Z0²/ZL.
