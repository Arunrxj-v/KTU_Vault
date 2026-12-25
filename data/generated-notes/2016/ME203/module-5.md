# Mechanics Of Fluids (ME203) - Module 5
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Boundary layer theory explains friction and separation near solid surfaces. Dimensional analysis and similitude then let engineers relate experiments on small models to full-size prototypes. Together they complete the core of the subject.

## Boundary layer concepts
When a real fluid flows over a plate, the no-slip condition creates a thin layer near the surface where velocity rises from zero to the free-stream value U. Its thickness delta grows with distance x. The flow is laminar near the leading edge, then transitions and becomes turbulent.

Characteristics: velocity gradient, shear stress at the wall, growth with x, and possible separation under an adverse pressure gradient.

**Past KTU question:** List four characteristics of a boundary layer; explain three methods of preventing boundary layer separation with sketches.

## Boundary layer thicknesses
- Displacement thickness: delta* = integral (1 - u/U) dy. It measures the streamline shift caused by the layer.
- Momentum thickness: theta = integral (u/U)(1 - u/U) dy. It measures the loss of momentum.
- Energy thickness: delta** = integral (u/U)(1 - (u/U)2) dy.

For the linear profile u/U = y/delta: delta* = delta/2, theta = delta/6 and delta** = delta/3. For u/U = 2(y/delta) - (y/delta)2: delta* = delta/3, theta = 2delta/15.

**Exam tip:** Show the integral steps. The examiner usually gives marks for the limits and substitution, not only the final fraction.

**Past KTU question:** Derive displacement and momentum thickness for flow over a flat plate; find all thicknesses for u/U = y/delta.

## Momentum integral equation and drag
Apply the momentum principle to a control volume in the boundary layer. Von Karman's momentum integral equation is

    tau0 / (rho U2) = d(theta)/dx

with wall shear tau0 = mu (du/dy) at y = 0. The drag on one side of a plate of length L and width b is F_D = b integral tau0 dx, or from momentum: F_D = rho b U2 theta(L). For laminar flow, delta/x = 5/sqrt(Re_x) and C_f = 0.664/sqrt(Re_x). For turbulent flow, delta/x = 0.37/Re_x^0.2 and C_f = 0.072/Re_x^0.2.

**Past KTU question:** Derive the von Karman momentum integral equation; for a plate 450 x 150 mm in crude oil find the boundary layer thickness, shear stress and drag.

## Separation
Separation occurs when the pressure gradient is adverse (dp/dx > 0) and the near-wall fluid reverses direction. It causes a wake, more drag and vibration. Prevention methods: streamlined (streamlined) shapes, boundary layer suction, blowing or injection, vortex generators, rotating cylinders, and guide vanes. Separation is delayed by energising the slow-moving fluid.

## Dimensional analysis
Use the MLT system. Dimensions of common quantities: specific weight ML-2T-2, angular acceleration T-2, kinematic viscosity L2T-1, power ML2T-3.

Buckingham's pi theorem: if a phenomenon depends on n dimensional variables involving m fundamental dimensions, it can be described by n - m independent dimensionless groups.

**Past KTU question:** State Buckingham's pi theorem; determine dimensions of specific weight, angular acceleration, kinematic viscosity and power.

Example: pressure drop in a pipe, Delta p = f(D, L, V, mu, rho, k) has 7 variables and 3 dimensions, so 4 pi terms:

    Delta p/(rho V2),  rho V D/mu (Re),  L/D,  k/D

Example: fan efficiency eta = f(rho, mu, omega, D, Q) gives

    eta,  rho omega D2/mu,  Q/(omega D3)

**Past KTU question:** Fan efficiency worked as dimensionless parameters; propeller thrust including viscosity, density and speed of sound.

## Similarity and model laws
Model and prototype must be geometrically, kinematically and dynamically similar; dynamic similarity needs equal force ratios:
- Reynolds number Re = rho V D/mu - viscous forces (pipe flow, fully submerged bodies).
- Froude number Fr = V/sqrt(g L) - gravity waves (ships, open channels).
- Euler number Eu = Delta p/(rho V2) - pressure forces.
- Weber number We = rho V2 L/sigma - surface tension.
- Mach number M = V/c - compressibility.

Reynolds model law: Vm/Vp = (Lp/Lm)(nu_m/nu_p) when the same fluid is not used. Froude model law: Vm/Vp = sqrt(Lm/Lp). Force ratios follow from F = rho V2 L2.

**Past KTU question:** Explain geometric, kinematic and dynamic similarity; explain Reynolds and Froude model laws with applications; a submarine 1:30 model in a wind tunnel - find air speed and drag ratio given viscosities and densities; list applications of model testing.

## Quick self-check
1. What is displacement thickness? - The distance the boundary would have to be displaced to give the same mass-flow deficit.
2. How many pi terms for 7 variables and 3 dimensions? - Four.
3. Which model law applies to a ship? - Froude law, because gravity waves dominate.
