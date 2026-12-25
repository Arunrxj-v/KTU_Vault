# Aircraft Systems and Instruments (AO403) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys modern control systems (digital fly-by-wire, autopilot, active control technology) and the engine-related systems: fuel systems for piston and jet engines, lubrication systems, and starting and ignition systems. The focus is on system components and operating principles.

## Modern control systems - digital fly-by-wire
In a fly-by-wire (FBW) system the mechanical linkage between cockpit and control surface is replaced by electrical wiring carrying pilot commands to flight control computers (FCCs), which drive hydraulic or electro-hydrostatic actuators. "Digital" means the FCCs process discrete signals with redundant channels.

Key points: redundancy (multiple lanes/computers), voting logic, and dissimilar hardware/software are used to reach high integrity; FBW removes cables and pulleys (weight saving), permits envelope protection (limiters) and gives consistent handling qualities via control laws.

**Exam tip:** list the redundancy architecture and the benefits (weight, envelope protection, tailoring) - both are exam staples.

## Autopilot system
An autopilot holds the aircraft in a desired attitude or flight path without continuous pilot input. Basic loop: sensors (gyros, accelerometers, air-data) → error detector (compare with selected attitude/altitude/heading) → controller (PID laws) → servos/actuators → control surfaces, with the aircraft as the plant in a closed loop.

Modes: pitch hold, altitude hold, heading select, navigation tracking (VOR/LOC/ILS autoland), auto-throttle. Components: flight director computer, attitude gyro, servos, disengage/override mechanism.

Key points: autopilot inner loop stabilises attitude; outer loops hold flight-path variables; the pilot must be able to override or disconnect instantly.

## Active control technology (ACT)
ACT uses feedback to reshape the aircraft's dynamic response: fly-by-wire with relaxed static stability (RSS), where the aircraft is intentionally unstable and the computer provides artificial stability. Benefits: smaller tail surfaces, lower drag and weight, gust alleviation, ride comfort, load alleviation and flutter suppression.

Key points: ACT distinguishes "control configured vehicle" concepts (CCV) from passive stability; reliability must be extremely high because the aircraft is unflyable without the computer.

## Fuel systems - piston and jet engines
The fuel system stores, filters, meters and delivers fuel at the correct pressure and flow.

Piston-engine components: tank(s), selector valve, strainer/filter, primer, fuel pump, carburettor or fuel-injection unit, mixture control, lines and drains.

Jet-engine components: tank(s), boost pumps, low-pressure shut-off valve, engine-driven high-pressure pump, fuel/oil heat exchanger, fuel metering unit (hydromechanical or FADEC-controlled), flow divider, fuel nozzles, and fuel control for starting.

Key points: fuel is also used as a coolant and a hydraulic fluid in some systems; water contamination and vapour lock are classic problems, hence sump drains and boost pumps. Multi-engine fuel systems use cross-feed valves so any engine can draw from any tank, and a fuel-management panel controls pumps and transfer.

## Multi-engine fuel systems
A typical twin/triple-jet system has wing and centre tanks, engine feed lines with boost and LP valves, a cross-feed/transfer manifold, jettison systems on some types, and quantity/temperature indication. Cross-feed permits balancing and continued operation after a tank or pump failure.

Key points: the control panel uses the "ENGINE MASTER + CROSSFEED" logic; fuel imbalance has limits; total usable fuel excludes unusable quantities.

## Lubricating systems - piston and jet engines
Piston engines: wet-sump or dry-sump systems - oil tank/sump, pump, filter, cooler, pressure and scavenge pumps, and galleries to bearings and cylinder walls. Functions: reduce friction and wear, cool, clean, seal and protect against corrosion.

Jet engines: dry-sump recirculating system - oil tank, pressure pump, filter, air/oil (fuel/oil) heat exchanger, jets to bearing compartments, scavenge pumps returning oil to the tank, and a de-oiler/separator vent. Oil pressure and temperature are monitored.

Key points: the pressure and scavenge sides must be balanced; low oil pressure is an emergency condition; oil grade and consumption limits are specified by the manufacturer.

## Starting and ignition systems
Piston engines: starter motor (electric), impulse magneto coupling, ignition switches, magnetos/electronic ignition.
Jet engines: starter (air turbine, electric or cartridge), start valve, ignition exciter and igniter plugs, start sequence controlled by FADEC - fuel and ignition switched on only after the engine reaches a minimum RPM (light-off speed).

Key points: the start cycle is cranking → ignition on → fuel on → light-off (EGT rise) → self-sustaining speed → starter cut-out; hot starts are detected by excessive EGT and aborted by cutting fuel.

**Exam tip:** the jet start sequence with its speed/EGT checkpoints is a very common 9-mark question.

## Quick self-check
1. What are the main elements of an autopilot loop? - Sensors, error detector, controller, servo/actuator, control surface and aircraft, closed through feedback.
2. What is a cross-feed valve for? - Allowing any engine to draw from any tank, balancing fuel and continuing operation after a pump/tank failure.
3. What are the functions of engine oil? - Lubrication, cooling, cleaning, sealing and corrosion protection.
