# Thermal Engineering (ME204) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the steam power plant: the Rankine cycle and its reheat and regenerative improvements, boiler types and auxiliaries, and steam nozzles including friction and supersaturation.

## Simple Rankine cycle
The ideal steam power cycle: isentropic pumping, constant-pressure heat addition in the boiler, isentropic expansion in the turbine and constant-pressure condensation.
- Thermal efficiency: η = (w_t - w_p)/q_in = [(h3 - h4) - (h2 - h1)]/(h3 - h2).
- Pump work is small compared with turbine work (back-work ratio typically a few percent).
- Specific steam consumption SSC = 3600/w_net kg/kWh measures plant size for a given output.
- Lower condenser pressure raises efficiency but is limited by the cooling-water temperature.
**Exam tip:** Use steam-table enthalpies throughout - ideal-gas formulas are invalid for steam.

## Reheat and regenerative cycles
- Reheat: expand partway, return the steam to the boiler, then expand again; it improves turbine-exit dryness and can increase work output.
- Regenerative: bleed steam heats the feedwater, raising the mean temperature of heat addition and so improving efficiency.
- Reheating does not always improve efficiency; the gain depends on the reheat pressure chosen.
**Exam tip:** The efficiency is still net work over heat input, but heat input must include both the boiler and the reheater.

## Steam boilers
A boiler is a pressure vessel that generates steam from water using fuel heat.
- Fire-tube (Cochran): hot gases pass through tubes surrounded by water; compact, low pressure, modest capacity.
- Water-tube (Babcock & Wilcox): water flows in tubes with hot gas outside; high pressure, large capacity, safer.
- Mountings: safety valve, water-level indicator, pressure gauge, fusible plug, blow-off cock, feed check valve.
- Accessories: economiser, air preheater, superheater, feed pump and draught equipment.
**Exam tip:** Mountings are safety and control devices; accessories improve plant performance.

## Steam nozzles
A nozzle is a varying-area duct that converts enthalpy into kinetic energy.
- Exit velocity: V = √[2(h1 - h2) × 1000] m/s for enthalpies in kJ/kg.
- Friction reduces the exit velocity and increases the exit dryness fraction.
- Nozzle efficiency: η_n = V_actual²/V_isentropic².
- Critical pressure ratio ≈ 0.577 for saturated steam and ≈ 0.546 for superheated steam.
- Supersaturated flow: rapid expansion delays condensation (the Wilson line), leaving a metastable state that behaves like superheated steam and shifts the critical ratio.
**Exam tip:** Friction always raises the exit entropy and the exit dryness fraction.

## Quick self-check
1. Write the thermal efficiency of a simple Rankine cycle. → η = [(h3 - h4) - (h2 - h1)]/(h3 - h2).
2. Why is a water-tube boiler preferred for high pressure? → Tubes carry water under pressure with gas outside, giving better safety and higher capacity.
3. What does supersaturation mean in a nozzle? → Condensation lags the expansion, so the steam remains metastable beyond the saturation line.
