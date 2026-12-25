# Fluid Machinery (ME206) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers the hydrodynamic force of a jet on plates and vanes, then applies it to impulse and reaction turbines. It develops velocity triangles, Euler's turbine equation, and the design of Pelton and Francis wheels.

## Impact of jets

A jet of velocity \(V\) and area \(a\) strikes a surface; the force is found from the momentum equation.

- **Fixed flat plate (normal):** \(F = \rho a V^2\).
- **Moving flat plate (velocity \(u\)):** relative velocity is \(V-u\), so \(F = \rho a (V-u)^2\); work rate \(= F u\).
- **Fixed curved vane (deflection \(\theta\)):** \(F_x = \rho a V^2(1-\cos\theta)\).
- **Moving curved vane:** \(F = \rho a (V-u)^2(1-\cos\theta)\), work \(= Fu\).

Efficiency of the vane is \(2u(V-u)^2(1-\cos\theta)/V^3\), maximized at \(u = V/3\) for a single vane.

For a **series of vanes** on a wheel, the jet hits many vanes successively, so \(F = \rho a (V-u)(1-\cos\theta)(V-u)\) with the full jet mass flow; efficiency is maximized at \(u = V/2\).

**Exam tip:** For series of vanes the maximum efficiency condition is \(u=V/2\), whereas for one vane it is \(u=V/3\); state which case the problem is.

## Hydraulic turbines: impulse and reaction, degree of reaction

- **Impulse turbine:** pressure drop occurs in the nozzle; the wheel runs in air at atmospheric pressure (Pelton).
- **Reaction turbine:** pressure drops across both guide vanes and runner; the runner is submerged in water (Francis, Kaplan).
- **Degree of reaction** \(R\) is the ratio of static pressure drop across the runner to total head across the stage: \(R = 1 - \frac{u_1 v_{u1} - u_2 v_{u2}}{2gH}\) idea; for \(R=0\) the machine is purely impulse.

## Pelton wheel

A Pelton wheel has one or more jets striking double-cup buckets on a horizontal wheel.

- Bucket deflects the jet through about \(165^\circ\) (so \(\theta\approx 165^\circ\), \(1-\cos\theta \approx 1.98\)).
- Velocity ratio \(\phi = u/V_1 \approx 0.45\text{–}0.5\), giving maximum efficiency near \(\phi=0.5\).
- Jet ratio \(m = D/d\) (\(D\) pitch diameter, \(d\) jet diameter), typically 10–14, governing the number of jets and buckets.
- Design follows from net head \(H\), speed, and power: \(V_1 = C_v\sqrt{2gH}\).

Euler's equation for turbines: \(W = u_1 v_{u1} - u_2 v_{u2}\) per unit mass (with sign conventions), and hydraulic efficiency \(\eta_h = \frac{u_1 v_{u1} - u_2 v_{u2}}{gH}\).

**Exam tip:** For Pelton, the runner speed is the same at inlet and outlet (\(u_1=u_2=u\)); use it to simplify Euler's equation.

## Francis turbine

An inward-flow reaction turbine with guide vanes, a runner and a draft tube.

- Velocity triangles at inlet (outer) and outlet (inner) determine work: \(W = u_1 v_{u1} - u_2 v_{u2}\).
- The outlet is often designed for minimum whirl (\(v_{u2}\approx0\)), the best-efficiency condition.
- Degree of reaction is typically around 0.5 for medium-specific-speed Francis runners.
- Outward-flow reaction turbines exist but are less common.

Efficiencies: hydraulic \(\eta_h\), mechanical \(\eta_m\), and overall \(\eta_o = \eta_h\eta_m\eta_{\text{vol}}\).

## Quick self-check

1. **What plate speed maximizes the work of a single jet on a flat plate?** \(u=V/2\).
2. **How does a Pelton turbine differ from a Francis turbine?** Pelton is an impulse wheel driven by jets at atmospheric pressure; Francis is a submerged reaction turbine with pressure drop across the runner.
3. **State Euler's turbine equation.** Work per unit mass \(W = u_1 v_{u1} - u_2 v_{u2}\).
