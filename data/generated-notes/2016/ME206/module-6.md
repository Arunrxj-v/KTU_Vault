# Fluid Machinery (ME206) - Module 6

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers rotodynamic compressors: the centrifugal compressor with its velocity diagrams, slip factor and surging, the axial-flow compressor with degree of reaction, and other positive-displacement blowers and compressors (Roots, vane, screw).

## Centrifugal compressor: working and velocity diagram

Air enters axially at the impeller eye, is accelerated radially, and leaves into a diffuser where velocity is converted to pressure.

- Velocity triangle at outlet: \(u_2 = \omega r_2\), relative \(v_2\), absolute \(V_2\) with whirl \(v_{u2}\).
- Unlike a pump, the density changes across the stage, so continuity in mass flow must be used: \(\dot m = \rho_1 Q_1 = \rho_2 Q_2\).
- Backward-curved vanes are usual for stability.
- Impeller, diffuser and volute each serve a distinct role.

## Work done, power required, blade widths

Euler's work for the compressor, per unit mass:

\[ W = u_2 v_{u2} - u_1 v_{u1} \]

(with \(v_{u1}\approx0\) for radial entry). Power \(P = \dot m W\).

Blade widths from continuity:
\[ b_2 = \frac{\dot m}{2\pi r_2 \rho_2 v_{r2}} \]
(impeller outlet), and similarly for the diffuser using the local radial velocity and density.

- Larger density at outlet means smaller blade width for the same mass flow.
- The diffuser width follows from the same continuity principle with \(V_2\).

**Exam tip:** Remember to use the local density in each continuity equation; treating the gas as incompressible is the standard mistake in this section.

## Isentropic efficiency, slip factor and pressure coefficient

- **Isentropic efficiency:** \(\eta_{is} = \frac{h_2 - h_1}{h_{2s}-h_1}\), comparing actual enthalpy rise with the isentropic one.
- **Slip factor:** \(\sigma = \frac{v_{u2}'}{v_{u2}}\), ratio of actual whirl to ideal whirl; slip reduces the work delivered: \(W = \sigma u_2^2\) for radial vanes.
- **Pressure coefficient:** \(\psi = \frac{W}{u_2^2}\), a dimensionless measure of work transfer.

## Surging and choking

- **Surging:** unstable flow reversal when discharge is reduced below a limit at a given speed; the compressor cannot maintain pressure and flow oscillates. It damages blades and must be avoided by an anti-surge line.
- **Choking:** the maximum flow limit when the relative velocity reaches sonic speed at the throat; further pressure reduction does not increase flow.

**Exam tip:** Surging is a low-flow phenomenon, choking a high-flow phenomenon; keep the two separate in explanations.

## Axial flow compressors: working, velocity diagram, degree of reaction

Air flows axially through rotating and stationary blade rows (stages), each stage delivering a modest pressure rise.

- Velocity triangle: rotor gives tangential velocity increase; the stator diffuses and redirects.
- Work per stage: \(W = u(v_{u2} - v_{u1})\).
- **Degree of reaction** \(R = \frac{\Delta p_{\text{rotor}}}{\Delta p_{\text{stage}}}\); for constant axial velocity and symmetric triangles \(R = 1 - \frac{v_{u1}+v_{u2}}{2u}\), and \(R=1/2\) when the velocity diagram is symmetric.
- Many stages are needed for a high overall pressure ratio; advantages are higher flow and smaller frontal area.

## Roots blower, vane compressor, screw compressor

- **Roots blower:** two meshing lobed rotors trap and displace air; no internal compression (external compression in the receiver), high flow, modest pressure ratio.
- **Vane compressor:** sliding vanes in a rotor within an offset casing; eccentric geometry gives compression with smooth delivery.
- **Screw compressor:** two helical rotors mesh to compress gas continuously; oil-injected versions are common; high pressure ratio, compact and quiet.

**Exam tip:** Compare blowers versus compressors by pressure ratio and mention the lack of internal compression in the Roots blower.

## Quick self-check

1. **What causes surging?** Operation below the minimum stable flow at a given speed, causing flow reversal and pressure oscillation.
2. **Define slip factor.** The ratio of actual whirl velocity to the ideal (theoretical) whirl velocity at the impeller outlet.
3. **What is the degree of reaction in an axial stage?** The fraction of the stage static pressure rise occurring across the rotor.
