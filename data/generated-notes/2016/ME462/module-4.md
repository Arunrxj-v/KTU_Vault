# Propulsion Engineering (ME462) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Rocket propulsion uses the momentum of ejected propellant and carries its own oxidiser. This module covers the operating principles of the various rocket classes, chemical-rocket performance parameters and solid propellants with burning-rate and grain-configuration ideas.

## General operating principles
From Newton's third law, the rocket pushes on the exhaust and the exhaust pushes the rocket:

`F = m_dot Ve + (pe − pa) Ae`

Because the oxidiser is carried, a rocket works in vacuum; thrust actually rises with altitude as pa falls.

## Types of rockets
- **Chemical:** energy from combustion - solid, liquid, hybrid.
- **Electrical:** electrothermal (resistojet, arcjet), electrostatic (ion), electromagnetic (MPD) - very high exhaust velocity but low thrust.
- **Nuclear:** nuclear thermal (a reactor heats the propellant) and nuclear electric.
- **Solar:** solar thermal (concentrated sunlight heats the propellant) and solar sail (radiation pressure).

**Exam tip:** electric and nuclear rockets have high specific impulse but small thrust, so they suit orbit transfers and long missions, not launch.

## Chemical rockets
- **Solid:** fuel and oxidiser mixed in the grain - simple, storable, high thrust, but difficult to throttle.
- **Liquid:** fuel and oxidiser in separate tanks - high Isp, controllable, complex.
- **Hybrid:** solid fuel with a liquid or gaseous oxidiser.

Liquid types: monopropellant (one liquid decomposes, e.g., hydrazine) and bipropellant (fuel + oxidiser); hypergolic propellants ignite on contact. Rockets are also classified by pressurisation (pressure-fed, pump-fed) and by use (boosters, upper stages, missiles, sounding rockets).

## Performance parameters
- **Specific impulse:** `Isp = F / (m_dot g0)` (seconds); for matched pressure `Isp = Ve/g0`.
- **Effective exhaust velocity:** `c = Isp g0 = Ve + (pe − pa)Ae/m_dot`.
- **Characteristic velocity:** `c* = pc At / m_dot` (combustion performance).
- **Thrust coefficient:** `CF = F / (pc At)`, with
`CF = sqrt(2γ²/(γ−1)) (2/(γ+1))^((γ+1)/(γ−1)) [1 − (pe/pc)^((γ−1)/γ)] + (pe − pa)Ae/(pc At)`.
- `F = CF × pc × At`.
- Energy path: chemical energy of the propellants → thermal energy → kinetic energy of the jet; combustion efficiency and nozzle efficiency measure the losses.

Simple problem: a rocket burns 50 kg/s with Ve = 2,500 m/s at matched pressure. Then F = 50 × 2,500 = 125 kN and Isp = 2500/9.81 ≈ 255 s.

## Solid propellants
- **Types:** double-base (nitrocellulose + nitroglycerine), composite (oxidiser crystals in a rubber binder, e.g., AP/HTPB), composite modified double base, and smokeless/clean propellants.
- **Burning rate:** `r = a pc^n` (Saint Robert's law), where a depends on the propellant and its initial temperature and n is the burning-rate exponent (typically 0.2-0.6). Because burning rate rises with chamber pressure, the equilibrium pressure follows `F ∝ pc^(1+1/(1−n))` through the balance of gas generation and nozzle flow.
- **Grain configurations:** tube (neutral), star and slotted (progressive then neutral), multi-perforated, wagon wheel; burns can be progressive (surface grows), neutral (constant) or regressive (surface shrinks).
- **Typical fuels and oxidizers:** aluminium fuel, AP (ammonium perchlorate), ammonium nitrate, potassium nitrate, RDX/HMX; binders such as HTPB and PBAN.
- **Selection:** specific impulse, density (density impulse), burning characteristics, mechanical properties, ageing, safety, smoke signature and cost.

## Quick self-check
1. Why does rocket thrust work in vacuum? - The oxidiser is carried on board, so no atmospheric oxygen is needed.
2. Define Isp. - Thrust divided by the weight flow of propellant, F/(m_dot g0).
3. What is Saint Robert's law? - The burning rate r = a pc^n.
