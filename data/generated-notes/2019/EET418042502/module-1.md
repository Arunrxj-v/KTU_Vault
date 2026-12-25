# ELECTRIC AND HYBRID VEHICLES (EET418042502) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces electric and hybrid vehicles - their history, why they matter, the main types and how their powertrains are laid out. It then surveys the motors used in EV and HEV drives: induction, permanent-magnet, BLDC, IPM and switched reluctance machines, together with their control and applications.

## History, evolution and importance
- Electric cars existed in the late 1800s, lost ground to cheap petrol vehicles, and returned from the 1990s due to emissions and oil concerns.
- Hybrids bridged the gap in the early 2000s; modern EVs grew with lithium-ion batteries.
- Social and environmental importance: zero tailpipe emissions, lower noise, energy security and reduced fossil-fuel dependence.
- Remaining challenges: charging infrastructure, battery cost and range.

## Types of electric and hybrid vehicles
- **BEV**: battery electric vehicle - motor only, charged from the grid.
- **HEV**: hybrid - engine plus motor, battery charged on board.
- **PHEV**: plug-in hybrid with a larger battery.
- **FCEV**: hydrogen fuel-cell electric vehicle.
- Hybrids are also classed as micro, mild or full depending on how much electric assistance they give.

## Basic components and architecture
- Major components: battery pack, battery management system (BMS), motor/generator, inverter, DC-DC converter, on-board charger, gearbox, thermal management and vehicle control unit.
- Architectures: series, parallel, series-parallel (power split) and pure electric.
- Energy flow: battery → inverter → motor → gearbox → wheels; regenerative braking reverses it.

## HEV fundamentals: configurations, controls, applications
- **Series**: the engine drives a generator and the motor drives the wheels; the engine is mechanically decoupled.
- **Parallel**: engine and motor can both drive the wheels.
- **Series-parallel**: a planetary gear set splits engine power between wheels and generator.
- Controls decide the torque split from speed, load and state of charge.
- Applications: passenger cars, buses and two-wheelers.

## Induction motors and drives
- Rugged, inexpensive and brushless - the traditional workhorse of EV drives.
- Synchronous speed \(n_s = 120f/p\); slip \(s = (n_s - n)/n_s\).
- Torque controlled by V/f, field-oriented control (FOC) or direct torque control (DTC).
- Applications: traction and industrial drives.

## Permanent magnet motors
- Neodymium-iron-boron: strongest magnets, but expensive and supply-sensitive.
- Ferrite: cheap and weaker, with lower temperature capability.
- Samarium-cobalt: good high-temperature behaviour at higher cost.
- Drives need rotor position information for accurate torque control.

## BLDC, IPM and SRM drives
- **BLDC**: trapezoidal back-EMF, 120° commutation, high power density.
- **IPM** (interior permanent magnet): magnets buried in the rotor; magnet torque plus reluctance torque, good field-weakening range.
- **SRM** (including W-axial layouts): no magnets; a salient steel rotor gives robustness and fault tolerance, at the cost of torque ripple and noise.

## Three-phase induction motor control
- Constant V/f keeps air-gap flux approximately constant below base speed.
- FOC decouples flux current \(i_d\) and torque current \(i_q\).
- Applications: traction, pumps and compressors.

## Quick self-check
1. Which HEV architecture mechanically decouples the engine from the wheels? - The series hybrid.
2. Why is an IPM motor attractive for traction? - It gives magnet torque plus reluctance torque and a wide field-weakening range.
3. What does V/f control keep approximately constant? - Air-gap flux, by scaling voltage with frequency.
