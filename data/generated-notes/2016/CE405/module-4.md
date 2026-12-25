# ENVIRONMENTAL ENGINEERING I (CE405) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 4 explains how treated water reaches consumers: distribution network layouts, methods of distribution, and hydraulic analysis of networks by the Hardy Cross and equivalent-pipe methods, with EPANET as the standard computer tool.

## Layout of distribution networks
- **Dead-end (tree) system:** branch lines off a main; cheap but water stagnates at ends; suits small areas.
- **Grid iron system:** intersecting mains; good circulation and less stagnation, but more valves and higher cost.
- **Ring system:** mains form closed loops around blocks; supply remains reliable when a section is shut off.
- **Radial system:** water is pumped from a central station in all directions; many pumps and higher operating cost.

Components include service reservoirs (elevated and ground), mains, sub-mains, branch lines, service connections, valves, meters and hydrants. Minimum residual pressure must be met at the highest consumer point (commonly about 7 m for a one-storeyed building and 17 m for three storeys).
**Exam tip:** Explain why grid/ring layouts suit large cities: circulation prevents stagnation and a failure stays local.

## Methods of distribution
- **Gravity system:** the source is higher than the town; no pumping; cheapest where elevation allows.
- **Pumping system:** pumps deliver directly; pressure varies through the day.
- **Combined gravity and pumping:** pumps lift to a reservoir and gravity serves the distribution - the most common arrangement.

Distribution storage balances hourly variations: it stores during low demand and supplements during peak demand.

## Network analysis: Hardy Cross method
In a looped network, flows must satisfy continuity at every node and head loss around every closed loop must satisfy `Σ h_f = 0`.

Procedure:
1. Assume pipe flows that satisfy continuity.
2. Compute head loss `h_f = K Q^n` (n ≈ 1.85 for Hazen-Williams; `h_f = r Q²` for Darcy-Weisbach).
3. For each loop compute the correction `ΔQ = −Σ h_f / (n Σ (h_f/Q))`.
4. Apply ΔQ to every pipe in that loop (respecting the assumed flow direction) and repeat until ΔQ is negligible.

**Exam tip:** Sign convention matters: take clockwise flow as positive in a loop, and correct shared pipes by the sum of both loop corrections.

## Equivalent pipe method
A complex network is replaced by one equivalent pipe that has the same head loss for the same discharge.
- Pipes in series: for the same diameter, equivalent length `L_e = Σ L_i` (or `K_e = Σ K_i`).
- Pipes in parallel: for `h = r Q²`, the equivalent resistance satisfies `1/√r_e = Σ 1/√r_i`; each branch has the same head loss and the flows add.
This simplifies analysis but is approximate where loops share flows.

## EPANET
EPANET is a public-domain hydraulic and water-quality modelling program from the US EPA. Inputs are pipes (length, diameter, roughness), junctions (demand, elevation), reservoirs/tanks, pumps and valves. It solves steady-state and extended-period simulations by the gradient method and reports pressures, flows, velocities, head losses, water age and chlorine residual. It is used for design checks, fire-flow analysis, calibration against field data and tank operating schedules.

## Quick self-check
1. Which distribution layout gives the best circulation? - Grid iron or ring layouts with looped mains.
2. State the two conditions a looped network must satisfy. - Continuity at each junction and Σ head loss = 0 around each loop.
3. What does Hardy Cross compute in each iteration? - A loop flow correction ΔQ applied to every pipe in that loop until the head-loss sums vanish.
