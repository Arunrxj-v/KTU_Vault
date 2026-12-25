# Thermal Engineering (ME204) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Steam turbines convert steam enthalpy into shaft work. This module covers classification and compounding, velocity diagrams and blade efficiency, multistage concepts - condition line, stage efficiency, reheat factor and degree of reaction - and turbine governing.

## Classification and compounding
- Classification: impulse (pressure drop only in nozzles), reaction (pressure drop in fixed and moving blades), axial or radial flow, condensing or non-condensing.
- Compounding reduces the rotor speed for a given enthalpy drop:
  - Velocity compounding (Curtis): one pressure stage, several moving rows with fixed guide rows.
  - Pressure compounding (Rateau): several pressure stages, each with nozzle and moving row.
  - Pressure-velocity compounding combines both.
- In an impulse stage the pressure is constant across the moving blades; in a reaction stage it falls across both fixed and moving rows.

## Velocity diagrams and work done
- Work per kg: w = u(Vw1 ± Vw2), where u is blade speed and Vw are whirl components (minus for a symmetrical impulse stage, plus for reaction).
- Blade (diagram) efficiency: η_b = 2u(Vw1 + Vw2)/V1².
- For a frictionless impulse stage at nozzle angle α, the optimum speed ratio is (u/V1)opt = cos α/2, giving η_b,max = cos² α.
- Graphical method: draw V1 at α, subtract u to get relative Vr1, apply blade friction to Vr2, then add u to get V2.
**Exam tip:** Draw the triangles to scale and state the sign convention before substituting.

## Multistage turbines
- Condition line: the actual expansion path on the h-s diagram through the stage inlet and outlet states; its slope reflects stage efficiency.
- Stage efficiency: η_stage = actual enthalpy drop / isentropic enthalpy drop for that stage.
- Reheat factor: RF = Σ(stage isentropic drops)/(overall isentropic drop) > 1, because losses in earlier stages increase the available drop in later ones.
- Degree of reaction: R = (rotor enthalpy drop)/(stage enthalpy drop), so R = 0 for a pure impulse stage and R = 0.5 for a symmetric reaction stage.
- Overall efficiency is approximately stage efficiency × reheat factor.
**Exam tip:** RF is always greater than one for a finite number of stages, which explains why the overall efficiency exceeds the stage efficiency.

## Governing of turbines
- Throttle (centrifugal) governing: a governor actuates a throttle valve; simple, but throttling losses reduce part-load efficiency.
- Nozzle governing: nozzle groups are opened or closed, maintaining full throttle pressure and avoiding throttling losses.
- An independent overspeed trip protects against governor failure.

## Quick self-check
1. What distinguishes an impulse from a reaction stage? → In an impulse stage pressure drops only in the nozzles; in a reaction stage it drops across moving blades too.
2. What is the optimum speed ratio for a frictionless impulse stage? → u/V1 = cos α/2, giving maximum diagram efficiency cos² α.
3. Why is the reheat factor greater than one? → Because each stage's losses increase the isentropic drop available in later stages, so the sum of stage drops exceeds the overall drop.
