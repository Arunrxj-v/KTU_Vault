# Introduction To Power Engineering (EET283) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Electricity is produced by converting other forms of energy - chemical, potential, nuclear or solar - into mechanical rotation and then into electrical energy. This module surveys the main generation technologies, their conversion chains and the economics that decide which plants run when.

## Thermal power plants
Coal, oil or gas is burned to raise high-pressure steam, which expands through a turbine coupled to a generator.
- Energy chain: chemical → thermal → mechanical → electrical.
- The steam cycle is the Rankine cycle: boiler, superheater, turbine, condenser and feed pump.
- Typical efficiency is 30-40%; plants are base-load workhorses but emit CO2, SO2 and particulates.
- Siting needs fuel supply, cooling water and a grid connection.

**Exam tip:** A plant with 1000 MW of heat input and 350 MW electrical output has an efficiency of 35%.

## Hydroelectric power
Falling or stored water drives a hydraulic turbine.
- Available power: P = ρ g Q H η, where Q is flow (m³/s), H the head (m) and η the overall efficiency.
- Schemes are run-of-river, storage (dam) or pumped storage.
- Fast starting makes hydro ideal for peak load and reserve; capital cost is high but running cost very low.

A tiny example: Q = 50 m³/s, H = 80 m, η = 0.85 gives P ≈ 1000 × 9.81 × 50 × 80 × 0.85 ≈ 33.4 MW.

## Nuclear power
Fission of heavy nuclei (U-235, Pu-239) releases heat inside a reactor.
- Components: fuel rods, moderator (water or graphite), control rods, coolant and shielding.
- The heat raises steam exactly as in a thermal plant, so the steam cycle is conventional.
- Advantages: very high energy density and no CO2 during operation. Challenges: capital cost, safety, radioactive waste and decommissioning.

## Solar and wind generation
- **Solar PV:** photons create electron-hole pairs in a semiconductor cell; efficiency is typically 15-22% and output falls as cell temperature rises.
- **Solar thermal:** mirrors concentrate sunlight to heat a fluid and drive a steam cycle.
- **Wind:** kinetic power P = ½ ρ A v³; the Betz limit (16/27 ≈ 59%) caps what can be extracted.
- Wind and solar are intermittent and non-dispatchable, so they need storage, backup or grid flexibility.

## Generation economics and the grid
- The daily load curve separates base load (always on), intermediate and peak load (expensive quick-start units).
- Load factor = average load / maximum demand; a higher factor means cheaper energy per unit.
- Generators are synchronous machines: frequency f = pN/120 (p poles, N rpm), so system frequency reflects the balance of generation and demand.
- The grid chain is generation → transmission → distribution → consumer.

## Quick self-check
1. What is the energy conversion chain in a thermal plant? - Chemical → thermal → mechanical → electrical.
2. Formula for hydro power? - P = ρgQHη.
3. Why is wind power called non-dispatchable? - Its output depends on the weather and cannot be scheduled on demand.
