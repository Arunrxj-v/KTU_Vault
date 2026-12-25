# Electric and Hybrid Vehicles (EE469) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module sets the scene for electric and hybrid mobility: their history and environmental case, the vehicle types and architectures, and the electric machines and drives that propel them.

## Introduction: history and importance
Electric vehicles existed in the 19th century and were displaced by the internal combustion engine; interest revived with oil crises, air-quality regulation and battery advances. Social and environmental importance: lower tailpipe emissions (zero at the vehicle for BEVs), reduced noise, high drivetrain efficiency (electric powertrain around 90% versus roughly 30% for an ICE), and reduced oil dependence. Challenges: charging infrastructure, battery cost, range, and emissions from electricity generation.

## Types of electric and hybrid vehicles
- **BEV:** battery electric - all energy from the battery.
- **HEV:** hybrid - ICE plus electric motor; **series** (engine only generates electricity), **parallel** (both drive the wheels), **series-parallel** (power-split).
- **PHEV:** plug-in hybrid with a larger battery.
- **FCEV:** fuel cell electric vehicle.
- **Micro/mild hybrids:** start-stop and 48 V assistance.

Basic components: energy storage (battery), power converter (inverter), electric motor, gearbox/transmission, charger, thermal management, and the vehicle control unit (VCU).

## Architecture of EV and HEV
EV architecture: battery → inverter → motor → transmission → wheels, with a charger and a DC-DC converter for auxiliary loads and a VCU managing torque, energy and safety.

HEV architecture adds the engine, generator and clutch or planetary power-split device; torque blending between engine and motor is the key control problem.

## Motors and drives
- **Induction motor:** rugged, cheap, magnet-free; field-oriented control; somewhat lower efficiency; used as a second motor in many EVs.
- **Permanent magnet motors:** high torque density and efficiency. Magnet types: **neodymium-iron-boron** (strongest, costly, temperature-sensitive), **ferrite** (cheap, weak) and **samarium-cobalt** (high-temperature capability, expensive).
- **BLDC:** trapezoidal back-EMF, simple six-step commutation, but torque ripple.
- **IPM (interior permanent magnet):** magnets inside the rotor, reluctance torque adds to magnet torque - the dominant EV traction machine.
- **SRM (switched reluctance):** rugged, magnet-free, but high torque ripple and noise; W-axial configurations exist.
- **Three-phase induction control:** V/f below base speed and field weakening above it; used in industrial drives and some EVs.

**Exam tip:** Compare motor types by torque density, cost, magnet dependence and control complexity.

## Quick self-check
1. Series vs parallel hybrid? - Series: the engine only generates; parallel: engine and motor both drive the wheels.
2. Which motor dominates EV traction? - IPM synchronous machines.
3. Why is the electric drivetrain efficient? - Fewer conversion stages and high motor/inverter efficiency.
