# Basics Of Civil & Mechanical Engineering (EST120) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers refrigeration and air conditioning principles, pumps and turbines, and mechanical power transmission elements - belt and chain drives, gears, gear trains and clutches.

## Refrigeration
Refrigeration is the removal of heat from a space maintained below surroundings' temperature.

- **Unit of refrigeration:** tonne of refrigeration (TR) = heat removal at 3.5 kW (actually 3.5167 kW), the rate needed to melt 1 tonne of ice in 24 hours.
- **Reversed Carnot cycle:** a refrigerator is a reversed heat engine; it absorbs Q_L at T_L and rejects Q_H at T_H with work input W = Q_H - Q_L.
- **COP (coefficient of performance):** COP_ref = Q_L/W. For a reversed Carnot cycle, COP = T_L/(T_H - T_L). COP can exceed 1 because it is not an efficiency.
- **Vapour compression cycle (description only):** compression of vapour, condensation, expansion through a throttle valve, evaporation in the evaporator. The compressor is the main work input.

## Psychrometry and Air Conditioning
- **Dry bulb temperature:** ordinary air temperature.
- **Wet bulb temperature:** temperature indicated by a thermometer with wet bulb; reflects evaporative cooling.
- **Dew point temperature:** temperature at which air becomes saturated and condensation begins.
- **Specific humidity (ω):** mass of water vapour per unit mass of dry air.
- **Relative humidity (RH):** partial pressure of vapour divided by saturation pressure at that temperature, expressed as a percentage.
- **Cooling and dehumidification:** air passing over a cooling coil below its dew point loses sensible and latent heat - both temperature and moisture content fall.
- **Layout:** window/split air conditioners have evaporator, compressor, condenser and expansion device; central systems use ducts, AHU coils and chillers.

## Pumps and Turbines
- **Reciprocating pump:** positive displacement; piston draws and pushes water through valves.
- **Centrifugal pump:** rotating impeller imparts kinetic energy, converted to pressure in the volute casing.
- **Pelton turbine:** impulse; high-head, low-flow; water jets strike buckets of a wheel.
- **Francis turbine:** reaction, mixed flow; medium head and flow.
- **Kaplan turbine:** propeller type, axial flow; low head, high flow.

Overall efficiency: η_overall = output power / input power. For pumps, water horsepower = ρ g Q H; input = shaft power. For turbines, output = ρ g Q H × η. Problems only require input/output power, no velocity triangles.

## Drives, Gears and Clutches
- **Belt drive:** transmits power between shafts via a flexible belt; slip limits speed ratio; velocity ratio = N₁/N₂ = D₂/D₁ for crossed/equal belts (open belt approximately).
- **Chain drive:** positive drive, no slip, suited to larger distances than gears.
- **Gear drive:** positive, compact; velocity ratio = T₂/T₁ = N₁/N₂.
- **Gear trains:** simple, compound, epicyclic (planetary) trains; epicyclic trains give large reductions in a compact housing, with sun, planet and ring gears.
- **Single plate clutch:** friction between a driven plate and flywheel/pressure plate transmits torque; torque capacity T = μ W R (approximately, uniform-pressure or uniform-wear assumption changes the radius factor).

**Exam tip:** for transmission problems, always state the assumption (no slip for gears/chains; slip percentage for belts) and keep units consistent.

## Quick self-check
1. Define COP of a refrigerator. → COP = heat removed / work input = Q_L/W.
2. What is dew point temperature? → The temperature at which air becomes saturated and condensation starts on cooling.
3. Differentiate Francis and Pelton turbines. → Francis is a reaction mixed-flow turbine for medium heads; Pelton is an impulse turbine for high heads.
