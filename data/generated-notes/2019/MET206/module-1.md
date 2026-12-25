# Fluid Machinery (MET206) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 1 applies the momentum equation to jets striking flat plates and develops the theory of the Pelton wheel, a high-head impulse turbine. It connects fluid mechanics fundamentals to the design of hydraulic power machines.

## Impact of a jet on a flat plate
The force exerted by a jet is obtained from the rate of change of momentum.
- Stationary plate normal to the jet: F = ρaV², where a is jet area and V jet velocity.
- Inclined plate (angle θ between jet axis and plate): normal force F_n = ρaV² sin θ, axial component F = ρaV² sin² θ.
- Moving plate with velocity u in the jet direction: relative velocity is (V − u), so F = ρa(V − u)² for a normal plate.
- Work done per second = F·u; efficiency η = 2u(V − u)/V², maximum at u = V/2.
**Exam tip:** always work in the jet's relative frame for moving plates.

## Pelton wheel
The Pelton wheel is an impulse turbine with double-cup buckets on a runner, used for high heads and low discharges.
- Jet velocity V = C_v√(2gH); bucket speed u = πDN/60.
- Work per second = ρQ(V − u)(1 + cos θ)u, where θ is the deflection angle (θ = 180° − bucket angle).
- Hydraulic efficiency η_h = 2u(V − u)(1 + cos θ)/V², maximum when u = V/2.
- It has a low specific speed, a spear/governor for regulation and a braking jet to stop the runner.
- Example from the model paper: H = 30 m, Q = 0.7 m³/s, u = 10 m/s, C_v = 0.98, bucket angle 160° gives V ≈ 23.8 m/s, power ≈ 187 kW and η_h ≈ 94%.
**Exam tip:** sketch the bucket velocity triangle and label the deflection angle; Pelton is an impulse turbine with zero degree of reaction.

## Layout and governing of the Pelton wheel
- The nozzle converts pressure head into kinetic energy; a spear moved by a servomotor controls the jet area and hence the flow.
- Buckets are split into two cups so the jet divides and the axial thrust is balanced.
- A braking jet can stop the runner when the main jet is closed.
**Exam tip:** draw the runner, nozzle, spear and casing in one labelled sketch.

## Quick self-check
1. What is the force of a jet on a stationary normal plate? Answer: ρaV².
2. At what bucket speed is Pelton efficiency maximum? Answer: u = V/2.
3. What is the degree of reaction of a Pelton wheel? Answer: zero.
