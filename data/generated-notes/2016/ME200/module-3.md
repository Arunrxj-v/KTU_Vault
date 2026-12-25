# FLUID MECHANICS AND MACHINERY (ME200) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers viscous flow through pipes - laminar and turbulent regimes, velocity distribution and major and minor losses - together with the Navier-Stokes equation, dimensional analysis by Buckingham's π theorem, and boundary layer theory.

## Pipe Flow and Reynolds Number
\(Re=\frac{\rho VD}{\mu}=\frac{VD}{\nu}\). Laminar flow is below about 2000, transitional between 2000 and 4000, and turbulent above 4000. The Reynolds number is the ratio of inertia to viscous forces.

## Shear Stress and Velocity Distribution
For fully developed laminar flow in a pipe, \(\tau=-\frac{dp}{dx}\frac{r}{2}\) (zero at the centre, maximum at the wall) and \(u(r)=\frac{\Delta p}{4\mu L}(R^2-r^2)\), a paraboloid. The average velocity is half the maximum: \(V=\frac{u_{max}}{2}\).

## Major and Minor Losses
- Hagen-Poiseuille: \(\Delta p=\frac{32\mu LV}{D^2}\) (laminar only).
- Darcy-Weisbach: \(h_f=f\frac{LV^2}{2gD}\); f is read from Moody's chart using Re and relative roughness \(\varepsilon/D\).
- Chezy: \(V=C\sqrt{RS}\) for open channels, with R the hydraulic radius.
- Minor losses: \(h_m=K\frac{V^2}{2g}\) for entrances, exits, bends, valves and fittings.
- Hydraulic gradient line (HGL) plots the piezometric head \(p/\rho g+z\); the total energy line (TEL) adds the velocity head and lies \(V^2/2g\) above the HGL.

## Navier-Stokes Equation
The momentum equation for a viscous fluid: \(\rho\frac{D\mathbf{V}}{Dt}=-\nabla p+\rho\mathbf{g}+\mu\nabla^2\mathbf{V}\) (stated without proof). It reduces to Euler's equation for inviscid flow.

## Dimensional Analysis - Buckingham's π Theorem
If a phenomenon depends on n variables involving m fundamental dimensions, there are \(n-m\) dimensionless π groups. Procedure: list the variables, write their dimensions, select m repeating variables covering all dimensions, form each π group with one remaining variable, and verify that each group is dimensionless.

## Boundary Layer Theory
The boundary layer is the thin region near the wall where viscous effects dominate. In laminar flow the thickness grows as \(\delta\propto x/\sqrt{Re_x}\); the turbulent boundary layer is thicker and contains a thin laminar sublayer. Laminar and turbulent layers differ qualitatively: laminar flow is smooth and stratified, while turbulent mixing transports momentum and delays separation. Boundary layer separation occurs when an adverse pressure gradient (\(\frac{dp}{dx}>0\)) retards the fluid near the wall until it reverses, producing a wake and form drag. Streamlining, suction and tripping can delay separation.

## Quick self-check
1. What does the Reynolds number compare?
   *Inertia forces to viscous forces.*
2. What is the laminar velocity profile in a pipe?
   *Parabolic, with the average velocity half the maximum.*
3. Why does a boundary layer separate?
   *An adverse pressure gradient decelerates the fluid near the wall until it reverses.*
