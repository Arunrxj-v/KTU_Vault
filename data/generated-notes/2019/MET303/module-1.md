# THERMAL ENGINEERING (MET303) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers steam power plant fundamentals: the Rankine cycle with its reheat and regenerative improvements, steam boilers with their mountings and accessories, and steam nozzles including friction effects and supersaturated flow. Numerical problems on cycles and nozzles are part of the syllabus, so steam-table practice matters.

## Steam Power Cycles

The **Rankine cycle** is the ideal cycle for steam power plants:

1. 1-2: pump - isentropic compression of liquid water;
2. 2-3: boiler - constant-pressure heat addition;
3. 3-4: turbine - isentropic expansion;
4. 4-1: condenser - constant-pressure heat rejection.

Thermal efficiency η = (W_turbine - W_pump) / Q_in ≈ (h3 - h4)/(h3 - h2), since pump work is small.

- **Reheat cycle:** steam is expanded to an intermediate pressure, reheated at constant pressure, and expanded again. It reduces exhaust moisture and can improve efficiency; optimum reheat pressure is typically in the range of about one-fifth to one-quarter of boiler pressure.
- **Regenerative cycle:** some steam is bled from the turbine to heat the feedwater in feedwater heaters (open or closed). This raises the mean temperature of heat addition and improves efficiency.

**Exam tip:** In numericals, find the turbine-exit state from s3 = s4 using steam tables and the dryness fraction x; never treat steam as an ideal gas.

## Steam Boilers

A **boiler** is a closed vessel that generates steam at pressure. Classification: fire-tube vs water-tube; low, medium or high pressure; natural or forced circulation; stationary or mobile.

- **Cochran boiler** (fire tube): vertical, multi-tubular, with the furnace inside and hot gases passing through tubes surrounded by water. Compact, moderate pressure and capacity.
- **Babcock and Wilcox boiler** (water tube): water inside inclined tubes with the fire outside; suitable for high pressure and large capacity, with economiser, superheater and air preheater.

**Mountings** are safety and control devices fitted to a boiler: safety valve, water level indicator, pressure gauge, fusible plug, blow-off cock, feed check valve and steam stop valve. **Accessories** improve efficiency: economiser, superheater, air preheater, feed pump and injector.

**Exam tip:** Mountings = safety/legal requirements; accessories = performance improvement - a classic short-answer distinction.

## Steam Nozzles

A nozzle converts enthalpy drop into kinetic energy.

- Types: converging (for subsonic), converging-diverging or de Laval (for supersonic), depending on the pressure ratio.
- Ideal exit velocity: V = √(2(h1 - h2)) = √(2000(h1 - h2)) when h is in kJ/kg.
- With friction the actual enthalpy drop is smaller: **nozzle efficiency** η_n = (h1 - h2')/(h1 - h2) = V_actual²/V_ideal². The velocity coefficient C_v = V_actual/V_ideal.
- **Critical pressure ratio:** p_c/p_1 = (2/(n+1))^(n/(n-1)); approximately 0.577 for saturated steam and 0.546 for superheated steam. Flow is choked when the back pressure falls below the critical value.
- **Supersaturated flow (Wilson line):** during very rapid expansion, condensation is delayed and steam stays in a metastable state, with properties deviating from equilibrium steam tables between the saturation line and the Wilson line.

## Quick self-check

1. How does reheat improve turbine performance? - It reduces exhaust moisture and can improve cycle efficiency.
2. Distinguish boiler mountings from accessories. - Mountings are safety devices; accessories improve efficiency.
3. Give the nozzle efficiency formula. - η_n = actual enthalpy drop / isentropic enthalpy drop = V_act²/V_ideal².
