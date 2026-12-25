# Earth And Earth Retaining Structures (CET396) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Retaining walls must resist the lateral pressure of the earth behind them. This module develops the classical earth-pressure theories - at-rest, Rankine and Coulomb - and shows how to compute active and passive pressures for simple and layered cases.

## Lateral earth pressure at rest
When a wall does not move, the soil remains at its initial stress state. Jaky's formula for normally consolidated soil:

**K0 = 1 − sin φ'**

with horizontal effective stress σ'h = K0 σ'v. Overconsolidated soils have higher K0. At-rest pressure is standard for rigid walls, basements and bridge abutments that cannot tolerate movement.

## Rankine theory
Rankine assumes a smooth vertical wall, homogeneous soil, and plastic equilibrium extending to the surface.

- **Active state:** the wall moves away from the soil; horizontal stress decreases to a minimum.
  **Ka = (1 − sin φ')/(1 + sin φ') = tan²(45° − φ'/2)**
- **Passive state:** the wall pushes into the soil; horizontal stress increases to a maximum.
  **Kp = (1 + sin φ')/(1 − sin φ') = tan²(45° + φ'/2)**

Pressure at depth z: **pa = Ka γ z − 2c√Ka** (cohesion reduces active pressure, and can create a tension crack near the surface). Passive: **pp = Kp γ z + 2c√Kp**.

For a surcharge q: add Ka q to the active pressure.

## Coulomb theory
Coulomb considers a wall friction angle δ and a plane failure wedge; it solves equilibrium of the wedge. It is more general (can handle wall batter and friction) but gives higher active earth pressure when wall friction is included; Rankine is a special case with δ = 0.

## Pressure diagrams
- Dry or moist sand: triangular diagram, resultant at one-third height from the base.
- Surcharge: rectangular addition.
- Water: hydrostatic pressure is added separately, with γw = 9.81 kN/m³; it is not reduced by Ka.
- Layered soils: each layer has its own γ and K; sum pressures at layer boundaries.

**Exam tip:** Always separate effective earth pressure from water pressure, and draw the diagram before computing the resultant.

## Compaction-induced pressure
Compacting backfill close to a wall can raise lateral pressure well above active values. Light equipment and keeping the roller away from the wall help; this is why many walls are designed for at-rest pressure.

## Quick self-check
1. What is K0 for φ' = 30°? - K0 = 1 − sin 30° = 0.5.
2. How do active and passive pressures differ? - Active is the minimum pressure when the wall yields outward; passive is the maximum when the wall pushes into the soil.
3. Why is water pressure added separately? - Pore water has its own hydrostatic pressure which acts in addition to effective earth pressure.
