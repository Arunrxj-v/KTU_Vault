# Industrial Process Control (IC401) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

Module 2 applies control ideas to chemical reactors and distillation towers: reactor temperature and pressure control, cascade structures and constraint optimisation, then column variables, pressure control, feed, boil-up and reflux control.

## Chemical Reactor: Flow Sheet Symbol and Temperature Control

The reactor is drawn as a vessel with jacket or coil, agitator, feed/product lines and cooling utility connection.

- A simple temperature control scheme uses a temperature transmitter (TT), a controller (TIC) and a control valve on the cooling water.
- The valve is a globe control valve sized for cooling-water flow, with a fail position chosen for safety (fail-open or fail-closed).
- The temperature response of an uncontrolled reactor to a step load change is slow and lagged, with dead time and thermal capacitance; an exothermic reaction can rise without limit.
- Recirculated cooling water: jacket water is pumped through a cooler, giving high, stable flow and a more uniform jacket temperature.
- Sensor location and agitation decide whether the measured temperature represents the reactor bulk.

**Exam tip:** For exothermic reactors the hazard is loss of cooling, so fail-safe valve action and a high-temperature trip matter as much as the controller.

## Cascade Control, Pressure Control and Constraint Optimisation

- Cascade control: the temperature controller (master) sets the set point of a cooling-water flow controller (slave), whose fast loop rejects cooling-water pressure upsets.
- Pressure control protects the vessel and affects boiling via vent/purge, feed pressure or condenser cooling.
- Maximised production by constraint optimisation: feed and cooling are pushed until a constraint (maximum temperature, pressure, catalyst activity or product specification) is reached, then held there.

## Distillation Equipment and Process

Distillation separates components by repeated vaporisation and condensation in a column with trays or packing, reboiler, condenser, reflux drum and feed point.

- Bubble point: temperature at which a liquid at a given pressure first produces a vapour bubble.
- Dew point: temperature at which a vapour at a given pressure first produces a liquid drop.
- Process: vapour rises, liquid falls, and the feed splits at its tray; light components go overhead, heavy ones to the bottoms.

## Column Variables and Manipulating Variable

Controlled variables: top and bottom composition, pressure, reflux-drum and base levels, tray temperatures. Manipulated variables: reflux flow, distillate flow, boil-up steam, feed flow, condenser cooling.

- Guidelines for the manipulating variable: choose one with a strong, fast, measurable effect; avoid two controls with one strong interaction; balance fast loops (pressure, level, flow) with slow composition loops.
- Degrees of freedom must balance: each controlled variable needs one manipulated variable.
- A sensitive-tray temperature is often used as a composition indicator.

**Exam tip:** Pressure, level and flow loops are fast; composition loops are slow and often cascaded from them.

## Column Pressure Control

Pressure is controlled first because it sets every boiling point and relative volatility.

- Liquid distillate with inert: inert accumulates; pressure is controlled by venting inert and condenser cooling-water flow.
- Liquid distillate with negligible inert: pressure is controlled by cooling water or flooding condenser area.
- Vapour distillate with inert: pressure is controlled by vent flow, with inert purged continuously.
- Vacuum system: a pump or ejector removes vapour; pressure is controlled by bleeding air or throttling the vacuum line.

## Feed, Boil-up and Reflux Control

- Feed flow is usually flow controlled; variable feed is handled by feed-forward adjusting reflux and boil-up.
- Feed temperature control sets the flashed vapour/liquid fraction entering the column.
- Boil-up control manipulates reboiler steam flow, often cascaded from tray temperature or pressure.
- Reflux control holds reflux flow or ratio; subcooled reflux changes internal reflux and needs compensation.

## Quick self-check

1. Distinguish bubble point from dew point.
   - Bubble point: liquid starts to vaporise; dew point: vapour starts to condense.
2. Why cascade a reactor temperature loop with a cooling-water flow loop?
   - The fast flow loop rejects cooling-water pressure disturbances before they reach reactor temperature.
3. Give one typical manipulated variable for top-product composition.
   - Reflux flow.
