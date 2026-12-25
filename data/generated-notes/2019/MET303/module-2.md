# THERMAL ENGINEERING (MET303) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module treats steam turbines: classification and compounding, velocity diagrams and work transfer, the condition for maximum efficiency, multistage concepts (condition line, stage efficiency, reheat factor, degree of reaction) and turbine governing methods. Graphical solution of velocity triangles is explicitly part of the syllabus.

## Classification and Compounding

- By action: **impulse** turbines (pressure drop only in fixed nozzles; constant pressure across moving blades) and **reaction** turbines (pressure drop in both fixed and moving blades).
- By flow: axial or radial; by steam condition: condensing or non-condensing; by pressure: high, medium or low; by number of stages: single or multistage.
- **Degree of reaction** R = enthalpy drop in the moving blades / enthalpy drop in the stage. R = 0 for pure impulse; R = 0.5 for the Parsons (50% reaction) turbine.

**Compounding** reduces rotor speed for a given overall enthalpy drop:
- **Velocity compounding (Curtis stage):** several moving rows separated by fixed guide rows; high energy per stage but lower efficiency;
- **Pressure compounding (Rateau):** a series of impulse stages;
- **Pressure-velocity compounding:** a combination of both.

## Velocity Diagrams and Work Transfer

Velocity triangles are drawn for the inlet and outlet of a moving blade row: absolute velocity V, relative velocity V_r, blade speed u, nozzle angle α, blade angles.

- Work per kg: W = u(V_w1 - V_w2), where V_w are whirl (tangential) components.
- Diagram efficiency: η_d = 2u(V_w1 - V_w2) / V1².
- Friction factor: k = V_r2/V_r1.

**Condition for maximum efficiency of a single-stage impulse turbine:** u = (V1 cos α)/2, giving η_max = cos²α/2 when k = 1.

**Exam tip:** Always resolve velocities into whirl and flow components, and keep the scale of the velocity diagram consistent - graphical questions are marked on correct triangles as much as on the final number.

## Multistage Turbines

- **Condition line:** the locus of steam states through the stages on the h-s chart; its slope reflects the stage performance.
- **Stage efficiency** compares actual to isentropic enthalpy drop per stage.
- **Reheat factor** = (sum of stage isentropic enthalpy drops) / (overall isentropic drop). It is greater than 1 because the steam is reheated internally between stages, so the overall efficiency exceeds the product implied by a single stage.
- **Degree of reaction:** 0.5 for Parsons stages, with symmetrical velocity triangles.

## Governing of Turbines

- **Centrifugal governing:** a rotating governor with flyballs moves a sleeve that operates the steam valve; it may throttle the steam or trip the turbine.
- **Nozzle governing:** the first stage is fed through several nozzle groups; the governor opens or closes groups as load changes. At part load, nozzle governing retains high steam pressure in the active nozzles and is more efficient than simple throttling.

## Quick self-check

1. State the maximum-efficiency condition for a single-stage impulse turbine. - u = (V1 cos α)/2.
2. Define reheat factor. - Sum of stage isentropic drops divided by the overall isentropic drop; it is greater than 1.
3. What is the degree of reaction of a Parsons turbine? - R = 0.5, i.e., half of the stage enthalpy drop occurs in the moving blades.
