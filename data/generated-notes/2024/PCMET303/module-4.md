# Fluid Mechanics and Machinery (PCMET303) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies fluid mechanics to turbomachinery: the impact of jets, velocity triangles, the classification and working of turbines and pumps, and their heads and efficiencies. It is the bridge from theory to the machines used in hydropower and pumping.

## Impact of jets on flat plates
A jet of velocity V and area A carries momentum flux ρAV².
- On a **fixed vertical plate**, the force is F = ρAV²; the jet splits symmetrically and leaves with no axial velocity.
- On a **moving vertical plate** at speed u, the relative velocity is (V - u), so F = ρA(V - u)².
- Work done per second is F·u; the maximum work occurs when u = V/3 for a single plate.
- For a series of blades the optimum is u = V/2.

## Impact on curved vanes and velocity triangles
- A jet striking a curved vane changes direction by angle θ. For a fixed vane, F = ρQ(V - V cos θ) in the jet direction; with θ = 180°, F = 2ρQV.
- For a moving vane, use the relative velocity: F_x = ρQ_r (V_r1 - V_r2 cos θ).
- **Velocity triangles** relate absolute velocity V, blade velocity u and relative velocity V_r: V = u + V_r.
- Components are whirl velocity V_w and flow velocity V_f; useful power P = ρQ V_w u.

**Exam tip:** Draw inlet and outlet triangles to scale; label u, V, V_r and the blade angles. Most turbine numericals reduce to reading them correctly.

## Classification of turbines and pumps
- **Turbines** (extract energy from fluid): impulse (Pelton) and reaction (Francis, Kaplan); classified by head (high, medium, low), flow direction (tangential, radial, mixed, axial) and specific speed.
- **Pumps** (add energy to fluid): centrifugal, reciprocating, rotary; classified by head and specific speed.
- Impulse turbines need high head and low discharge; reaction turbines suit medium to low head with large discharge.

## Pelton, Francis and Kaplan turbines
- **Pelton:** high-head impulse turbine; a spear nozzle creates a jet that strikes double-cupped buckets on a runner; the casing is not pressurised. Head H, jet velocity V = C_v√(2gH), hydraulic efficiency peaks near u ≈ V/2.
- **Francis:** medium-head mixed-flow reaction turbine; water enters radially through spiral casing and guide vanes, leaves axially; the runner is fully enclosed and the draft tube recovers exit energy.
- **Kaplan:** low-head axial-flow reaction turbine with adjustable runner blades and guide vanes; high specific speed and large discharge.
- Overall efficiency η_o = η_h × η_m × η_v = shaft power/(ρgQH).

## Centrifugal pumps
- Liquid enters the eye of a rotating impeller and gains energy from centrifugal action, then leaves through a volute or diffuser casing.
- Theoretical head from the impeller: H = (u₂V_w2 - u₁V_w1)/g; for radial entry, H = u₂V_w2/g.
- Manometric head H_m = head delivered to the pump; efficiencies: manometric, mechanical and overall.
- **Priming** fills the suction line with liquid before starting; otherwise an air lock prevents suction.
- **Cavitation** occurs when local pressure falls below vapour pressure, forming bubbles that collapse and erode the impeller; avoid it by keeping NPSH available above NPSH required.

## Reciprocating pumps
- A piston in a cylinder draws liquid through a suction valve and pushes it through a delivery valve; the flow is pulsating, so an air vessel is often fitted.
- Discharge Q = A L N (single-acting) or 2A L N (double-acting), with L stroke and N speed.
- **Slip** = (theoretical discharge - actual discharge)/theoretical discharge; **negative slip** occurs when the actual discharge exceeds the theoretical value.
- Work required per second = ρg Q H; efficiency is the ratio of water power to indicated power.

## Quick self-check
1. What is the optimum blade speed for a Pelton wheel? - About half the jet velocity (u ≈ V/2).
2. Which turbine suits low head and large discharge? - Kaplan turbine.
3. What is cavitation in a centrifugal pump? - Vapour bubbles forming at low-pressure regions and collapsing on the impeller, causing erosion.
