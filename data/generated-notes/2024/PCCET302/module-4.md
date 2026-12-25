# Fluid Mechanics (PCCET302) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers flow through orifices, pipe flow with major and minor losses, open-channel flow basics, and notches and weirs.

## Flow through orifices
An orifice is a small opening through which fluid discharges.
- Hydraulic coefficients: coefficient of contraction Cc = Ac/A, coefficient of velocity Cv = actual/ideal velocity, coefficient of discharge Cd = Cc Cv.
- Experimental determination: collect the jet (x, y coordinates give Cv via v = x√(g/2y)), measure the jet area for Cc and the actual discharge for Cd.
- Small orifice: Q = Cd √(2gH) A, H constant.

## Discharge through large orifices
For a rectangular orifice of width b and height h1 to h2 below the surface:
**Q = (2/3) Cd b √(2g) (h2^(3/2) − h1^(3/2))**.
- Free discharge, fully submerged and partially submerged cases differ only in the head limits and the surface of the jet.
- Time of emptying a rectangular tank of area A through an orifice at the bottom: **t = 2A(√H1 − √H2)/(Cd a √(2g))**.

**Exam tip:** Derive the large-orifice formula by integrating dQ = Cd b dh √(2gh) - a standard derivation.

## Pipe flow: major and minor losses
- Darcy-Weisbach: **hf = f L V²/(2gD)**, with f the friction factor (Darcy, = 4 × the friction coefficient in some texts). Reynolds number Re = ρVD/μ: laminar Re < 2000, transitional, turbulent Re > 4000.
- In laminar flow f = 64/Re; turbulent f depends on Re and relative roughness (Moody chart / Colebrook equation).
- Minor losses: entrance (0.5), exit (1.0), sudden contraction, bend, valve - each expressed as hL = K V²/2g (equations only).
- Hydraulic gradient line (HGL) plots piezometric head; total energy line (TEL) adds the velocity head and drops by hf over the length.
- Pipes in series: Q is common, losses add. Pipes in parallel: head loss is common, flows add.
- Equivalent pipe: a single pipe replacing a system - D_eq from hf = f L V²/(2gD) for the same Q.

**Exam tip:** Sketch HGL and TEL with the drop at each minor loss and the slope along the pipe - a favourite short question.

## Flow in open channels
- Comparison with pipe flow: open channel has a free surface at atmospheric pressure and gravity drives the flow; pipe flow is pressure driven.
- Classification: uniform/non-uniform, steady/unsteady, laminar/turbulent, subcritical/critical/supercritical (Froude number), open/closed conduits.
- Uniform flow is described by Manning's equation: V = (1/n) R^(2/3) S^(1/2).

## Flow through notches and weirs
- A notch is an opening in a tank wall; a weir is a notch with a length of channel upstream.
- Classification: rectangular, triangular (V), trapezoidal, stepped, broad-crested.
- Rectangular notch: **Q = (2/3) Cd b √(2g) H^(3/2)**.
- Triangular notch: **Q = (8/15) Cd tan(θ/2) √(2g) H^(5/2)**.
- Trapezoidal notch: sum of rectangular and triangular components.
- Velocity of approach Va adds to the head: use H + Va²/2g, and end contraction reduces the effective width.

## Quick self-check
1. Relation between the orifice coefficients? - Cd = Cc × Cv.
2. Darcy-Weisbach head loss? - hf = f L V²/(2gD).
3. Discharge over a triangular notch? - Q = (8/15) Cd tan(θ/2)√(2g) H^(5/2).
