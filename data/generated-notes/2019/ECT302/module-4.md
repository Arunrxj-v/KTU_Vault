# ELECTROMAGNETICS (ECT302) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
At high frequencies a pair of wires stops behaving as a short circuit and becomes a distributed transmission line. This module derives the line equations from a lumped L-C model, defines characteristic impedance, reflection coefficient, VSWR and input impedance, and shows how the Smith chart makes these calculations graphical. It ends with the hollow rectangular waveguide, its TE and TM modes, and the distinction between phase and group velocity.

## Transmission Line as Circuit Elements (L and C)
A line is modeled as infinitesimal sections with series R, L and shunt G, C per unit length:

∂V/∂z = −(R + jωL) I,   ∂I/∂z = −(G + jωC) V

For a lossless line (R = G = 0) these reduce to wave equations for V and I with velocity v = 1/√(LC).

## Transmission Line Equations and Characteristic Impedance
Solving the telegrapher's equations:

V(z) = V0⁺ e^(−γz) + V0⁻ e^(+γz),   I(z) = (V0⁺/Z0) e^(−γz) − (V0⁻/Z0) e^(+γz)

with γ = √((R+jωL)(G+jωC)) = α + jβ and

Z0 = √((R + jωL)/(G + jωC)),  which for a lossless line is Z0 = √(L/C)

Typical values: 50 Ω for RF, 75 Ω for video/coax, 300 Ω for twin-lead.

**Exam tip:** For a lossless line β = ω√(LC) = 2π/λ and v = 1/√(LC) - do not confuse β with the complex γ.

## Reflection Coefficient and VSWR
At the load, with load impedance ZL:

Γ = (ZL − Z0)/(ZL + Z0),   |Γ| ≤ 1

- The voltage standing wave ratio is VSWR = (1 + |Γ|)/(1 − |Γ|), from 1 (matched) to ∞ (open or short).
- The return loss in dB is −20 log|Γ|.
- Along a lossless line Γ rotates by −2βl while its magnitude is unchanged.
- Reflection maxima repeat every λ/2; a short-circuit load gives a voltage minimum at the load.

## Derivation of Input Impedance
Starting from V(l) and I(l) a distance l from the load:

Zin(l) = Z0 · (ZL + j Z0 tan βl) / (Z0 + j ZL tan βl)

Special cases worth memorizing:
- l = λ/4: Zin = Z0²/ZL - a quarter-wave transformer or impedance inverter.
- l = λ/2: Zin = ZL - the load repeats.
- Short circuit (ZL = 0): Zin = j Z0 tan βl (inductive).
- Open circuit (ZL = ∞): Zin = −j Z0 cot βl (capacitive).

**Exam tip:** The λ/4 match is the standard application: to match a load RL to a line, use a λ/4 section with Z0' = √(Z0 RL).

## Smith Chart Calculations
The Smith chart is a Γ-plane plot carrying constant normalized-resistance circles and constant-reactance arcs; it maps z = Z/Z0 = (1 + Γ)/(1 − Γ).

Procedure for a problem:
1. Normalize the load, zL = ZL/Z0, and locate the point.
2. Draw the VSWR circle through it (radius = |Γ|).
3. Move along the line by rotating the right angle (towards the generator is clockwise; λ/2 is one full turn).
4. Read the new normalized impedance, or the stub length where the circle crosses the unit circle (r = 1).

The VSWR is read directly where the circle crosses the real axis on the right.

## Hollow Rectangular Waveguide - TE and TM Modes
For a rectangular guide (width a along x, height b along y):

- Cutoff wavenumber kc = √((mπ/a)² + (nπ/b)²); cutoff frequency fc = (c/2)√((m/a)² + (n/b)²).
- **TE (H) modes** have Ez = 0; **TM (E) modes** have Hz = 0.
- The **dominant mode** is TE10 (for a > b), with fc,10 = c/(2a) - the lowest cutoff, which is why it is used.
- TM modes need both m ≥ 1 and n ≥ 1, so TM11 is the lowest TM mode.
- Propagation requires f > fc; below cutoff the wave is evanescent.

**Exam tip:** For TE10, the guide wavelength is λg = λ0/√(1 − (fc/f)²) - a formula you may be asked to derive or use.

## Group Velocity and Phase Velocity
- **Phase velocity** vp = ω/β = c/√(1 − (fc/f)²): it exceeds c in a waveguide, but no information travels at that speed.
- **Group velocity** vg = dω/dβ = c√(1 − (fc/f)²): the speed of the envelope (information and power), always below c.
- In a hollow guide they satisfy vp · vg = c².

**Exam tip:** The product relation is a one-line answer to "relate vp and vg".

## Quick self-check
1. *What is Zin of a λ/4 line terminated in ZL?* - Zin = Z0²/ZL.
2. *VSWR for a matched load?* - 1, since |Γ| = 0.
3. *Why is TE10 the dominant mode?* - It has the lowest cutoff frequency, c/(2a), when a > b.
