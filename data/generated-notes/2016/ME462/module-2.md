# Propulsion Engineering (ME462) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The theory of propulsion converts the thermodynamics of a jet engine into thrust and efficiency. This module derives the thrust equation, defines the efficiencies of the turbojet, analyses its ideal cycle and introduces propellers.

## Thrust equation
For a jet engine with inlet velocity V0 and exhaust velocity Ve:

`F = m_dot (Ve − V0) + (pe − p0) Ae`

where m_dot is the mass flow, pe and p0 the exit and ambient pressure, and Ae the exit area. For a fully expanded nozzle (pe = p0) the pressure term vanishes.
Thrust power = F × V0.

## Efficiencies
- **Propulsive efficiency:** `ηp = F V0 / (F V0 + ½ m_dot (Ve − V0)²) = 2 V0 / (Ve + V0)` for the ideal case. It is maximum when Ve ≈ V0 and low when the jet is much faster than the flight.
- **Thermal efficiency:** `ηth = power added to the jet / chemical energy of the fuel`.
- **Overall efficiency:** `ηo = ηp × ηth = (F V0) / (m_f × LCV)`.
- **Specific thrust** = F / m_dot; **thrust specific fuel consumption** TSFC = m_f / F.

**Exam tip:** ηp falls when jet velocity is much larger than flight velocity - the reason turbofans (lower Ve) beat turbojets at subsonic speeds.

## Thermodynamic analysis of the turbojet cycle
The ideal cycle is the Brayton cycle: isentropic compression (1-2), constant-pressure heat addition (2-3), isentropic expansion (3-4), constant-pressure heat rejection.
- Compressor work = turbine work for a single shaft driving only the compressor: `m_a cp (T2 − T1) = m_g cp (T3 − T4)`.
- The nozzle expands the remaining energy to the exhaust velocity: `Ve = sqrt(2 cp (T4 − T5))` for full expansion.
- Thermal efficiency of the ideal cycle: `ηth = 1 − 1/rp^((γ−1)/γ)`, where rp is the pressure ratio.
- Raising turbine entry temperature T3 increases specific thrust; raising pressure ratio increases thermal efficiency up to the optimum for a given T3.
- Real engines have compressor and turbine efficiencies, combustor and inlet pressure losses and a nozzle coefficient.

## Propellers
A propeller converts shaft power into thrust by accelerating air. Types:
- **Fixed pitch** - blade angle fixed; optimum at only one speed.
- **Variable pitch** - the angle can be changed for different speeds and loads.
- **Constant speed** - a governor changes pitch to keep rpm constant.
- **Feathering** - blades turned edge-on to reduce drag when the engine fails.

Propeller efficiency `η = thrust power / shaft power = F V0 / P_shaft`. Momentum (actuator-disc) theory shows it is maximum when the induced velocity is small compared with the flight speed.

## Quick self-check
1. Write the thrust equation. - F = m_dot(Ve − V0) + (pe − p0)Ae.
2. Give the ideal propulsive efficiency. - ηp = 2V0/(Ve + V0).
3. What is TSFC? - Thrust specific fuel consumption = fuel mass flow / thrust.
