# Fundamentals Of Momentum (RAT473) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module describes fluids in motion: the flow field, the continuity equation, and the classification of flows. These kinematic tools are prerequisites for applying the momentum balance to real systems.

## Flow description and classification
- **Lagrangian** description follows individual particles; **Eulerian** description watches fixed locations and records the velocity field V(x, y, z, t).
- **Steady** flow: properties do not change with time at a point. **Uniform** flow: velocity does not vary along the stream.
- **Streamlines** are tangent to velocity everywhere; in steady flow they coincide with particle paths.
- **Laminar** flow is smooth and orderly; **turbulent** flow is chaotic with eddies and mixing. The Reynolds number Re = rho V D / mu decides the regime.
- **Incompressible** flow has constant density - a good approximation for liquids and low-speed gases.

**Exam tip:** Always compute Re for a pipe problem: Re < 2300 laminar, Re > 4000 turbulent, in between transitional.

## Continuity equation
Conservation of mass for a control volume:

- General form: d/dt(integral rho dV) + integral rho (V . n) dA = 0.
- Steady flow through a stream tube: rho1 A1 V1 = rho2 A2 V2.
- Incompressible: A1 V1 = A2 V2 = Q (discharge, m^3/s), so velocity rises where the area narrows.
- For a pipe of diameter d, V = 4Q/(pi d^2).

**Worked micro-example:** water flows at 1 m/s through a 10 cm pipe that narrows to 5 cm. Since area falls by 4x, velocity becomes 4 m/s.

## Flow visualisation and measurement of velocity
- Streamlines, streaklines and pathlines are the three basic visual entities.
- The velocity field can be derived from a stream function psi for 2-D incompressible flow: u = dpsi/dy, v = -dpsi/dx.
- **Rotational** versus **irrotational** flow is decided by the vorticity omega = curl V; irrotational regions admit a potential phi with V = grad phi.
- Pitot tubes measure velocity from stagnation pressure, and laser/LDA or particle-image methods measure instantaneous fields in the laboratory.

**Exam tip:** A common derivation question asks you to apply continuity to a tank with a draining hole - relate outflow Q = A V to the falling surface level.

## Quick self-check
1. State the continuity equation for steady incompressible flow in a pipe. - A1 V1 = A2 V2.
2. What does a Reynolds number of 500 imply for pipe flow? - Laminar flow.
3. Define a streamline. - A curve everywhere tangent to the instantaneous velocity field.

~420 words. Good.
