# FLUID MECHANICS AND MACHINERY (ME200) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats fluids in motion: the kinematics of flow (flow types, material derivative, streamlines, stream function and velocity potential) and fluid dynamics (continuity, Euler and Bernoulli equations), plus the instruments used to measure flow - pitot tube, orificemeter, venturimeter and notches.

## Fluid Kinematics
- Descriptions: Lagrangian (follow a particle) and Eulerian (observe a fixed point).
- Types of flows: steady/unsteady, uniform/non-uniform, laminar/turbulent, compressible/incompressible, rotational/irrotational.
- Material derivative: \(\frac{DV}{Dt}=\frac{\partial V}{\partial t}+(V\cdot\nabla)V\); acceleration has local and convective parts.
- Streamline: tangent to the velocity at an instant; path line: trajectory of one particle; streak line: locus of particles that passed a given point. In steady flow all three coincide.
- Vorticity in two dimensions is \(\zeta=\frac{\partial v}{\partial x}-\frac{\partial u}{\partial y}\); if it is zero everywhere the flow is irrotational and a velocity potential exists.

## Stream Function and Velocity Potential
For two-dimensional incompressible flow the stream function satisfies \(u=\frac{\partial\psi}{\partial y}\), \(v=-\frac{\partial\psi}{\partial x}\), and continuity is automatically satisfied; the difference in \(\psi\) between two streamlines equals the discharge per unit depth.
In polar coordinates \(v_r=\frac{1}{r}\frac{\partial\psi}{\partial\theta}\) and \(v_\theta=-\frac{\partial\psi}{\partial r}\).
For irrotational flow the velocity potential satisfies \(u=\frac{\partial\phi}{\partial x}\), \(v=\frac{\partial\phi}{\partial y}\), and \(\nabla^2\phi=0\) (Laplace equation). Equipotential lines are orthogonal to streamlines; together they form the flow net, which is a graphical solution of Laplace's equation - counting flow channels and potential drops gives the discharge.

## Fluid Dynamics - Continuity, Euler and Bernoulli
- Continuity for incompressible flow: \(A_1V_1=A_2V_2\).
- Euler's equation along a streamline: \(\frac{dp}{\rho}+g\,dz+V\,dV=0\).
- Bernoulli's equation (steady, incompressible, inviscid, along a streamline): \(\frac{p}{\rho g}+z+\frac{V^2}{2g}=\) constant. For real flow with losses, \(\frac{p_1}{\rho g}+z_1+\frac{V_1^2}{2g}=\frac{p_2}{\rho g}+z_2+\frac{V_2^2}{2g}+h_L\).
**Exam tip:** Bernoulli is an energy equation per unit weight; its three terms are pressure head, datum head and velocity head.

## Flow Measuring Instruments
- Pitot tube: measures velocity from stagnation pressure, \(V=\sqrt{2gh}\), where h is the manometer reading converted to head.
- Orificemeter: \(Q=C_d\frac{A_1A_2}{\sqrt{A_1^2-A_2^2}}\sqrt{2gh}\), where \(C_d=C_cC_v\) accounts for jet contraction and friction losses.
- Venturimeter: the same equation with the throat as \(A_2\); \(C_d\approx0.98\).
- Notches: rectangular \(Q=\frac{2}{3}C_d b\sqrt{2g}H^{3/2}\); triangular \(Q=\frac{8}{15}C_d\tan\frac{\theta}{2}\sqrt{2g}H^{5/2}\). (Numerical problems on notches are not required.)

## Quick self-check
1. What does the stream function guarantee?
   *Continuity for two-dimensional incompressible flow.*
2. State Bernoulli's equation.
   *\(p/\rho g+z+V^2/2g\) = constant along a streamline for steady, inviscid, incompressible flow.*
3. Which instrument measures local velocity?
   *The pitot tube.*
