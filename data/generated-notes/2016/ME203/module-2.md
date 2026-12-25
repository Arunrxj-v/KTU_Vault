# Mechanics Of Fluids (ME203) - Module 2
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Fluid kinematics describes the motion of fluids without reference to the forces causing it. It covers the ways of describing flow, flow classification, the continuity equation, and the stream function and velocity potential used to analyse two-dimensional flow.

## Methods of describing fluid motion
- Lagrangian method: follows an individual fluid particle, giving its position as a function of time and its identity.
- Eulerian method: observes the velocity field v(x, y, z, t) at fixed points in space.

**Exam tip:** Write three or four clear points of comparison - what is tracked, the variables used, and where each is convenient. The Eulerian approach is usual in engineering because velocity fields are easier to measure.

**Past KTU question:** Differentiate between Lagrangian and Eulerian methods of fluid flow analysis.

## Classification of flows
- Steady or unsteady (velocity at a point changes with time or not).
- Uniform or non-uniform.
- Laminar or turbulent.
- Rotational or irrotational (vorticity zero or not).
- Compressible or incompressible.
- One, two or three dimensional.

## Continuity equation
Apply conservation of mass to an element dx dy dz:

    d(rho)/dt + d(rho u)/dx + d(rho v)/dy + d(rho w)/dz = 0

For incompressible flow this reduces to

    du/dx + dv/dy + dw/dz = 0

For a pipe with one inlet and one outlet, A1 V1 = A2 V2.

**Past KTU question:** Derive the continuity equation in three-dimensional Cartesian coordinates.

## Streamlines, path lines, streak lines and stream tube
- Streamline: curve whose tangent at every point gives the instantaneous velocity direction.
- Path line: trace of one particle over time.
- Streak line: locus of all particles that passed through a fixed point.
- Stream tube: bundle of streamlines forming a tube through which no flow crosses the wall.

In steady flow all three coincide.

## Stream function and velocity potential
For a two-dimensional incompressible flow the stream function psi satisfies

    u = dpsi/dy,   v = -dpsi/dx

It automatically satisfies continuity and exists even when the flow is rotational. Lines of constant psi are streamlines, and the difference between two values gives the discharge per unit depth.

For irrotational flow the velocity potential phi satisfies

    u = dphi/dx,   v = dphi/dy

and Laplace's equation: d2phi/dx2 + d2phi/dy2 = 0. Equipotential lines are orthogonal to streamlines; a grid of both is a flow net.

**Past KTU question:** Define streamlines, stream tube, path lines and streak lines; define the properties of the stream function and velocity potential and show that streamlines and equipotential lines are orthogonal.

## Worked examples
- psi = 2xy at P(2, 3): u = dpsi/dy = 2x = 4, v = -dpsi/dx = -2y = -6, so V = sqrt(16 + 36) = 7.21 units.
- phi = x(2y - 1) at P(4, 5): u = dphi/dx = 2y - 1 = 9, v = dphi/dy = 2x = 8, so V = sqrt(81 + 64) = 12.04 units. To find psi, integrate u = dpsi/dy = 2y - 1: psi = y2 - y + f(x); then v = -dpsi/dx = -f'(x) = 2x, so f(x) = -x2 + C and psi = y2 - y - x2 + C.

**Past KTU question:** Velocity potential phi = x(2y - 1) - find velocity and stream function at P(4, 5); stream function psi = 2xy - find velocity at P(2, 3).

## Circulation, vorticity and acceleration
Circulation is Gamma = closed integral of V.ds. Vorticity is zeta = dv/dx - du/dy; it is twice the angular velocity and is zero in irrotational flow. Acceleration has a local part dv/dt and a convective part (V.grad)V.

**Past KTU question:** Distinguish between circulation and vorticity; differentiate local and convective acceleration; define a flow net and list four of its uses.

## Quick self-check
1. Which function satisfies continuity automatically? - The stream function psi.
2. What does a flow net consist of? - Streamlines and equipotential lines.
3. For steady flow, which lines coincide? - Streamlines, path lines and streak lines.
