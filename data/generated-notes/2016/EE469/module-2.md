# Electric and Hybrid Vehicles (EE469) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Energy storage and power conversion decide an EV's range, weight and cost. This module covers battery chemistries and charging, supercapacitors and flywheels, fuel cells, motor controllers and inverters with FOC and SVPWM, and gearboxes and transmissions.

## Batteries and storage devices
- **Lithium-ion:** high energy density and low self-discharge; LFP (safe, durable), NMC/NCA (higher energy). The dominant EV battery.
- **Nickel metal hydride (NiMH):** mature technology used in early hybrids; lower energy density.
- **Sodium-based batteries:** abundant materials, lower cost, lower energy density - emerging.
- **Metal-air batteries:** very high theoretical energy, but poor recharge efficiency and cycle life.
- **Supercapacitors:** very high power density, fast charge/discharge, low energy - used for acceleration buffering.
- **Flywheels:** mechanical storage, high power, limited energy and safety concerns.

Comparison metrics: specific energy (Wh/kg), specific power (W/kg), cycle life, cost and safety.

## Battery charging and equalisation
Charging strategies: constant current-constant voltage (CC-CV), pulse charging, and optimised profiles balancing time against life. **Charge equalisation** keeps series cells at equal state of charge: passive (dissipative resistors) or active (shuttling charge via capacitors, inductors or converters), extending pack life.

## Fuel cells
A **hydrogen fuel cell** electrochemically combines H₂ and O₂ to give electricity and water. The PEM (proton exchange membrane) type is the practical automotive choice. **Practical efficiency** is 40-60% against a theoretical Gibbs free-energy limit of about 83%, reduced by activation, ohmic and concentration losses. Waste heat and hydrogen storage are the main challenges. Applications: FCEVs, buses and stationary backup.

## Motor controllers, inverters and modulation
The inverter converts DC to three-phase AC using IGBT or MOSFET switches. **Automotive IGBT vs MOSFET selection:** IGBTs suit high-voltage, high-power with moderate switching frequency; SiC MOSFETs switch faster with higher efficiency at higher cost.
- **FOC (field-oriented control):** transforms stator currents into d-q components aligned with rotor flux; the d-axis controls flux and the q-axis controls torque, giving fast, smooth torque control.
- **SVPWM (space vector PWM):** synthesises the reference voltage from adjacent active vectors and zero vectors. It uses the DC bus better than sine PWM and produces lower harmonic distortion.

## Gearbox and transmission
Single-speed reduction gears dominate BEVs; multi-speed gearboxes improve high-speed efficiency but add cost and complexity. **Gear ratio selection** balances top speed against torque requirement: ratio = motor speed at maximum vehicle speed / wheel speed. Gearbox types: manual, automatic, CVT and DCT. Optimisation considers efficiency maps, NVH and durability. The transmission includes the final drive and differential.

**Exam tip:** Explain SVPWM using the hexagon diagram and the dwell-time equations.

## Quick self-check
1. Why is Li-ion dominant? - High specific energy and cycle life at acceptable cost.
2. What is FOC's advantage? - Independent control of flux and torque via the d-q transformation.
3. What does charge equalisation do? - Balances series cell voltages to extend pack life.
