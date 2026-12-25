# Industrial Process Control (IC401) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

Module 3 covers heat exchanger control: types, process characteristics, degrees of freedom, and practical schemes for liquid-to-liquid exchangers, steam heaters, condensers and reboilers. The focus is on choosing a manipulated variable and on bypass versus throttling.

## Heat Exchanger Types, Terminology and Process Characteristics

- Types: double-pipe, shell-and-tube, plate, air-cooled, condenser, reboiler and steam heater.
- Terminology: hot and cold streams, shell side and tube side, process fluid and utility, inlet/outlet temperatures, approach temperature, LMTD and overall coefficient UA.
- Process characteristics: outlet temperature responds to flow and inlet temperature with dead time and lag; a large exchanger has significant thermal capacity.
- Heat duty: Q = UA·LMTD = m·cp·ΔT.

## Degrees of Freedom (DOF)

- DOF = number of independent variables minus the number of independent equations that define the process.
- For a simple exchanger, one manipulated flow often provides one DOF to control one outlet temperature.
- To control two outlet temperatures simultaneously you need two independent manipulated variables (for example, two bypass valves).
- Count DOF before drawing a control scheme: more controlled variables than manipulated variables means the scheme is impossible.

**Exam tip:** A control scheme that ignores DOF will fail on the real plant even if it looks right on paper.

## Liquid-to-Liquid Heat Exchanger Control

- Two-way valve control: throttle the hot stream. Simple and cheap, but downstream flow varies and the exchanger may foul at low flow.
- Bypass control: a three-way valve splits hot fluid between the exchanger and a bypass. Total flow downstream stays constant, which is the main advantage.
- Balancing the three-way valve: its two ports are characterised so combined flow stays steady as it strokes; a badly balanced valve gives flow upsets.
- Replacing the three-way valve with two two-way valves: often cheaper and easier to maintain, but the valves must be coordinated and have compatible fail positions.

**Exam tip:** Prefer bypass when downstream users need constant flow; prefer throttling when simplicity and energy saving matter more.

## Steam Heater Control

Steam heaters condense steam to heat a process stream; heat release depends on steam pressure and condensate removal.

- Steam throttling: a valve in the steam line controls flow and hence duty. Fast, but nonlinear and can cause water hammer if condensate backs up.
- Condensate throttling: a valve on the condensate line floods the tubes and reduces effective area. Slower but smooth, and it keeps steam pressure available.
- Level control: holds condensate level to avoid water hammer and loss of area.
- Bypass control: process fluid bypasses part of the heater, giving a fast temperature response.
- Cascade loop on a steam heater: a temperature controller (master) sets the set point of a steam-flow or condensate-flow controller (slave), which rejects steam-pressure upsets quickly.

## Condensers and Reboilers

- Condenser: removes latent heat from overhead vapour; control is by cooling-water flow, flooded condenser area or bypass. Condenser duty directly affects column pressure.
- Control of condenser: a pressure controller often manipulates cooling water or the vent; a flooded condenser gives a wide range.
- Reboiler: adds heat at the column bottom; control by steam flow, condensate throttling or hot-process-fluid flow.
- Control of reboiler: often cascaded from a tray temperature or bottom composition; base level is controlled separately.

**Exam tip:** Condenser and reboiler duties are the two ends of the column energy balance; change one and pressure, reflux and composition all respond.

## Quick self-check

1. Why is bypass control often preferred on a liquid-to-liquid exchanger?
   - It keeps total downstream flow constant while changing duty.
2. What does DOF mean?
   - The number of independent variables that must be fixed to define the process state.
3. In a steam-heater cascade, what is the slave loop?
   - The steam-flow (or condensate-flow) controller, whose set point comes from the temperature controller.
