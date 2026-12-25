# Basics Of Civil & Mechanical Engineering (EST120) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces engineering thermodynamics through the analysis of air-standard cycles - Carnot, Otto and Diesel - and their efficiencies. It then describes IC engines, their systems and modern fuel-injection and hybrid concepts.

## Thermodynamic Cycles
A thermodynamic cycle is a sequence of processes returning the working fluid to its initial state. For a closed cycle, net work W_net = Q_in - Q_out and thermal efficiency η = W_net/Q_in.

### Carnot Cycle
Four reversible processes:
1. Isothermal heat addition at T_H.
2. Isentropic expansion.
3. Isothermal heat rejection at T_C.
4. Isentropic compression.

Efficiency: **η_Carnot = 1 - T_C/T_H** (temperatures in kelvin). It is the maximum possible efficiency between two reservoirs; in the P-v and T-s diagrams it is a rectangle on the T-s plane.

### Otto Cycle (constant volume heat addition)
Processes: 1-2 isentropic compression, 2-3 constant-volume heat addition, 3-4 isentropic expansion, 4-1 constant-volume heat rejection.

**η_Otto = 1 - 1/r^(γ-1)**, where r = compression ratio V₁/V₂ and γ = Cp/Cv.

Heat supplied Q_in = m Cv(T₃ - T₂); heat rejected Q_out = m Cv(T₄ - T₁); W_net = Q_in - Q_out.

### Diesel Cycle (constant pressure heat addition)
Processes: isentropic compression, constant-pressure heat addition, isentropic expansion, constant-volume heat rejection.

**η_Diesel = 1 - [1/(r^(γ-1))] × [(ρ^γ - 1)/(γ(ρ - 1))]**, where ρ = cut-off ratio V₃/V₂.

**Exam tip:** for air-standard problems use Cp = 1.005 and Cv = 0.718 kJ/kgK; convert temperatures to kelvin.

## IC Engines
- **SI engine:** spark ignition, petrol (or gas), homogeneous mixture, Otto cycle idealisation.
- **CI engine:** compression ignition, diesel, fuel injected at the end of compression, Diesel cycle idealisation.
- **Four-stroke cycle:** suction, compression, expansion (power), exhaust - two revolutions of the crank.
- **Two-stroke cycle:** all processes in one revolution, using ports and scavenging; higher power-to-weight but less efficient and more polluting.

**Parts:** cylinder block, head, piston, piston rings, connecting rod, crankshaft, flywheel, valves, spark plug or fuel injector, camshaft.

**Efficiencies (definitions only):** indicated thermal efficiency, brake thermal efficiency, mechanical efficiency, volumetric efficiency.

## Engine Systems
- **Air system:** filter, intake manifold, throttle (SI), turbocharger (CI).
- **Fuel system:** carburettor (older petrol), MPFI (multi-point fuel injection), CRDI (common rail direct injection for diesel).
- **Cooling:** air or water cooling, radiator, thermostat, water pump.
- **Lubrication:** oil pump, filter, galleries; reduces friction, seals and cools.
- **Hybrid engines:** combine an IC engine with an electric motor and battery to improve efficiency and reduce emissions.

## Quick self-check
1. Write the Carnot efficiency expression. → η = 1 - T_C/T_H.
2. How does the Otto cycle differ from the Diesel cycle? → Otto adds heat at constant volume; Diesel adds heat at constant pressure.
3. What is the function of CRDI? → Common-rail direct injection supplies pressurised diesel to injectors for precise, high-pressure injection.

(Note: the numeric Otto-cycle problem in the exam is solved by applying the T₂/T₁ = r^(γ-1) relations and the heat equations above.)
