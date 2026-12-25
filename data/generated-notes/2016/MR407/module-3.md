# Autotronics (MR407) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Electric and hybrid vehicles shift the automotive energy path from combustion to electric traction. This module describes the components of an electric vehicle, hybrid architectures, fuel cells, traction control and recent developments.

## Components of an electric vehicle

- **Battery pack:** stores energy (lithium-ion is standard); determines range and cost.
- **Battery management system (BMS):** monitors cell voltage, current and temperature; balances cells and protects against overcharge/over-discharge.
- **Electric traction motor:** converts electrical to mechanical energy; permanent-magnet synchronous or induction machines are common.
- **Inverter/power electronics:** converts DC battery voltage into variable-frequency AC for the motor (and back during regeneration).
- **DC-DC converter:** supplies the low-voltage 12 V bus for electronics.
- **Charger and charge port:** converts grid AC to DC for the battery; supports slow and fast charging.
- **Thermal management, dashboard, and braking system:** keep the pack cool and coordinate regenerative braking.

**Past KTU question:** List the components of an electric vehicle and their purpose.

## Hybrid vehicles

A hybrid electric vehicle (HEV) combines an internal combustion engine with electric propulsion and a battery.

- **Series hybrid:** the engine drives a generator only; the electric motor drives the wheels.
- **Parallel hybrid:** engine and motor both can drive the wheels.
- **Series-parallel (power-split):** a planetary gearset blends both paths; used by many full hybrids.
- **Plug-in hybrid (PHEV):** larger battery, chargeable from the grid, enabling meaningful electric-only range.
- **Regenerative braking:** the motor acts as a generator, recovering kinetic energy back into the battery.

**Past KTU question:** Explain the concept of hybrid vehicles and list the components of a hybrid vehicle with a short note on each.

## Fuel cells

A fuel cell converts chemical energy directly into electricity. In a proton-exchange membrane fuel cell (PEMFC):

- Hydrogen is supplied to the anode and split into protons and electrons.
- Protons cross the membrane; electrons travel through an external circuit (producing work).
- Oxygen from the cathode side combines with protons and electrons to form water.

The only tailpipe emission is water, and refuelling is fast, but hydrogen storage, cost and platinum catalysts remain challenges. Fuel-cell vehicles are essentially electric vehicles with a fuel-cell range extender.

**Past KTU question:** Write short notes on fuel cells or the energy sources of hybrid vehicles.

## Traction control system

Traction control prevents wheel spin during acceleration, especially on slippery surfaces.

- Wheel-speed sensors compare driven and non-driven wheels.
- When a driven wheel spins faster than the vehicle speed, the ECU intervenes.
- Interventions: reduce engine torque (throttle/fuel/ignition retard), apply the brake to the spinning wheel, or shift torque to the other side.
- It shares sensors and hydraulics with ABS and ESP; it is part of the broader vehicle stability family.

**Past KTU question:** What do you mean by the traction control system of a vehicle?

## Recent developments

- Higher-voltage architectures (800 V) and ultra-fast charging.
- Solid-state and sodium-ion batteries for safety and cost.
- Wide-bandgap semiconductor inverters (SiC, GaN) for efficiency.
- Wireless charging and vehicle-to-grid (V2G) energy sharing.
- Increased packaging of ADAS and over-the-air updates in EVs.

**Past KTU question:** Write down the recent developments in hybrid vehicles.

## Quick self-check

1. **What does the BMS do?** Monitors and protects battery cells, balances them and estimates state of charge.
2. **Which hybrid layout lets both engine and motor drive the wheels?** A parallel (or power-split) hybrid.
3. **How does regenerative braking recover energy?** The motor is driven as a generator by the wheels, charging the battery.
