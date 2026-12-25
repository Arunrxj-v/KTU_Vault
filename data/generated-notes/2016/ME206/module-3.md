# Fluid Machinery (ME206) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module starts with rotary motion of liquids (free, forced and spiral vortices), then covers rotodynamic pumps, especially the centrifugal pump: velocity triangles, head, efficiency, characteristics, cavitation, NPSH and specific speed.

## Rotary motion of liquids: free, forced and spiral vortex flows

- **Forced vortex:** the fluid rotates as a rigid body, \(v_\theta = \omega r\). A free surface is a paraboloid. Energy increases outward.
- **Free (irrotational) vortex:** circulation is constant, \(v_\theta r = K\). The surface is a hyperboloid and the flow has zero vorticity away from the origin.
- **Spiral vortex:** combination of a free vortex and a source or sink; streamlines spiral outward or inward. It models flow in pump casings and around turbine runners.

Example: \(v_\theta = cr^n\) has vorticity \(\zeta = \frac{1}{r}\frac{d(rv_\theta)}{dr}\); forced vortex \(n=1\) gives \(\zeta=2\omega\), free vortex \(n=-1\) gives \(\zeta=0\).

**Exam tip:** Distinguish the two vortices by their velocity laws \(v_\theta \propto r\) (forced) versus \(v_\theta \propto 1/r\) (free).

## Rotodynamic pumps: centrifugal pump impeller types

A centrifugal pump adds energy by rotating an impeller inside a casing.

- Impellers: open, semi-open and closed; radial, mixed-flow and axial-flow types.
- Backward-curved vanes (\(\beta_2<90^\circ\)) are stable; forward-curved give more head but unstable operation; radial vanes are a compromise.
- The volute casing collects the discharge; the diffuser type has guide vanes around the impeller.

## Velocity triangles, manometric head, work and efficiency

At inlet (1) and outlet (2): absolute velocity \(V\), relative \(v\), tangential \(u\).

- Euler's head: \(H_e = \frac{u_2 v_{u2} - u_1 v_{u1}}{g}\) (ideal).
- Manometric head \(H_m = H_e\eta_h\), and the actual head is measured across the pump: \(H_m = \frac{p_2-p_1}{\rho g} + \frac{V_2^2-V_1^2}{2g} + (z_2-z_1)\).
- Efficiencies: manometric \(\eta_m = H_m/H_e\), overall \(\eta_o = \frac{\rho g Q H_m}{P_{\text{shaft}}}\).

For a centrifugal pump, \(H \approx \frac{u_2^2}{g}\left(1 - \frac{Q}{A_2 u_2 \tan\beta_2}\right)\) for ideal radial entry, showing head falls as discharge rises for backward-curved vanes.

**Exam tip:** Draw the velocity triangles carefully; the whirl component \(v_{u2}\) is what enters Euler's head.

## H-Q characteristic, system characteristic and operating point

- **Pump characteristic:** \(H\) versus \(Q\) at constant speed; it typically falls with \(Q\).
- **System characteristic:** \(H_s = H_{st} + kQ^2\), rising with \(Q\).
- **Operating point:** intersection of the pump and system curves. It should lie near the best-efficiency point.
- Pumps in series add heads; pumps in parallel add discharges.

## Cavitation in centrifugal pumps, NPSH

Cavitation occurs at the impeller eye when the pressure falls below vapour pressure.

- **NPSH available:** \(NPSH_a = \frac{p_1}{\rho g} + \frac{V_1^2}{2g} - \frac{p_v}{\rho g}\) (at the pump suction), or \(H_a - h_s - h_f - H_v\) for a suction lift.
- **NPSH required:** the minimum at the pump inlet given by the manufacturer, \(NPSH_r = \sigma_c H\) approximately.
- Avoid cavitation by ensuring \(NPSH_a > NPSH_r\), lowering the pump or pressurizing the suction.

**Exam tip:** NPSH is a head (metres), not a pressure; keep all terms in head units.

## Type number, pumps in series and parallel, performance characteristics, specific speed and shape numbers

- **Specific speed:** \(N_s = \frac{N\sqrt{Q}}{H^{3/4}}\) classifies impeller shape: low (radial), medium (mixed), high (axial).
- **Type number/shape number:** dimensionless equivalents used to choose impeller form.
- **Series operation:** same \(Q\), heads add; useful for high heads.
- **Parallel operation:** same \(H\), discharges add; useful for large flows.
- Performance characteristics include efficiency, power and NPSH curves versus \(Q\).

## Quick self-check

1. **What distinguishes a forced from a free vortex?** Forced has \(v_\theta\propto r\) and constant vorticity; free has \(v_\theta\propto 1/r\) and zero vorticity.
2. **State the Euler head equation for a pump.** \(H_e = (u_2v_{u2} - u_1v_{u1})/g\).
3. **What is the condition to avoid cavitation?** \(NPSH_a > NPSH_r\).
