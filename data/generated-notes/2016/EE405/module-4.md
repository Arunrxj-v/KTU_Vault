# Electrical System Design (EE405) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with backup supplies and safety systems: standby generators and UPS, lifts, earthing and lightning protection, and solar photovoltaic generation. Earthing is the central safety topic on which the other systems depend.

## Standby DG with AMF panel and UPS
A diesel generator supplies standby power on mains failure. The **AMF (Automatic Mains Failure)** panel senses loss of mains, starts the DG, transfers the load, and retransfers when supply returns with a cool-down run. Essential protections: over/under voltage and frequency, overcurrent, earth fault, low oil pressure, high coolant temperature, over-speed and reverse power.

A **UPS** supplies uninterrupted power to critical loads: online (double conversion) for full protection; line-interactive and offline for lower cost. UPS design for a residence: compute critical load (router, PC, lights), choose VA/W with power factor and runtime, and battery Ah from **Ah = (VA × PF × runtime) / (battery voltage × efficiency)**, with isolation and ventilation.

## Lifts and elevators
Selection depends on traffic analysis (persons per hour), building height, speed (m/s), car capacity and machine type (traction/gearless MRL for high-rise, hydraulic for low-rise). Installation needs a dedicated shaft, machine room or machine-room-less design, counterweight, guide rails, safety gear, ARD (automatic rescue device), emergency alarm and intercom. Supply is three-phase from a separate feeder, and fire recall and emergency lighting are statutory.

## Earthing and soil resistivity
Earthing connects exposed metalwork and the neutral point to the general mass of earth, limiting touch and step voltage and providing a fault return path.
- **Soil resistivity (ρ)** by the Wenner four-electrode method: **ρ = 2πaR** (a = electrode spacing, R = measured resistance).
- Earth resistance of a single rod is approximately **R = (ρ / 2πL)[ln(4L/d) − 1]**.
- **Earth electrodes and methods:** **plate earthing** (copper or GI plate buried with charcoal and salt), **pipe earthing** (GI pipe) and **rod earthing** (driven rod).
- **Improving earth resistance:** deeper or multiple electrodes in parallel, larger area, chemical treatment (bentonite), and bonding to a common earth grid.
- **Earth continuity conductor:** the protective conductor bonding metalwork, sized to carry fault current for the disconnection time.

Target earth resistance is typically 1 Ω for substations and 5-10 Ω or less for domestic installations depending on supply rules.

## Substation earthing and lightning protection
Substation earthing is a mesh/grid calculated for step and touch potential (IS 3043, IEEE 80 principles). **Lightning protection** uses air terminations (rod, mesh, catenary), down conductors and earth terminations, with the protective volume designed by the rolling-sphere or angle method; surge arresters protect incoming lines.

## Solar PV systems
A PV module produces DC from series/parallel-connected cells.
- **Standalone:** PV → charge controller → battery → inverter → load.
- **Grid-interactive:** PV → inverter → mains, with anti-islanding protection.

Sizing: array power from daily energy demand divided by peak sun hours and system losses; battery from autonomy; inverter from load. A **smart meter** measures, records and communicates; a **net meter** allows export and import to be netted, crediting exports.

**Exam tip:** Explain earthing as a safety system (touch/step voltage) and tabulate plate, pipe and rod earthing by application.

## Quick self-check
1. Soil resistivity formula for the Wenner method? - ρ = 2πaR.
2. What is the AMF panel's job? - Start the DG and transfer load automatically on mains failure.
3. How does net metering differ from a normal meter? - It records both import and export and bills the net energy.
