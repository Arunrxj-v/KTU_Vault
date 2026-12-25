# ELECTRIC AND HYBRID VEHICLES (EET418042502) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with the power electronics and drivetrain hardware of an EV - motor controllers, inverter switching devices, field-oriented control and space-vector PWM, gearboxes and transmissions. It then covers charging infrastructure and protocols, battery pack engineering, sensors, safety standards and thermal management.

## Motor controllers and inverters
- The inverter converts DC from the pack into three-phase AC for the motor; DC-DC converters supply auxiliary and low-voltage loads.
- The controller regulates torque and speed with current loops and PWM, and allows bidirectional (regenerative) operation.
- Protection includes gate drivers, overcurrent sensing, desaturation detection and thermal monitoring.

## IGBT and MOSFET selection for automotive use
- **IGBT**: strong at high voltage and current, moderate switching frequency, higher switching loss.
- **MOSFET** (including SiC and GaN devices): lower switching loss and better high-frequency behaviour, increasingly used in traction inverters.
- Selection criteria: voltage and current rating, switching and conduction losses, thermal resistance, ruggedness, cost and operating temperature range.

## FOC and SVPWM
- **FOC** transforms the three-phase currents into rotor-frame components \(i_d\) and \(i_q\); torque depends mainly on \(i_q\) and flux on \(i_d\), and PI loops regulate both.
- **SVPWM** synthesises a rotating voltage vector from adjacent active vectors and zero vectors; it uses the DC bus about 15% better than sinusoidal PWM and reduces harmonic distortion.
- Together they give smooth torque, low losses and fast dynamic response.

## Gearbox and transmission
- Gear ratio \(i = n_{motor}/n_{wheel} = T_{wheel}/T_{motor}\); it is chosen between top speed and gradeability efficiency.
- Kinds: single-speed reduction (most EVs), two-speed, automatic, CVT and planetary units.
- Gearbox optimisation matches the motor efficiency map and reduces weight, loss and cost.
- The transmission - often with a differential - delivers torque to the wheels.

## Charging infrastructure
- **AC charging** uses the on-board charger (typically 7-22 kW) - slow but cheap.
- **DC fast charging** is off-board (50 kW and above) with large connectors.
- **Wireless (inductive) charging** and **battery swapping** suit fleets and fixed routes.

## Charging protocols
- **CHAdeMO**: Japanese DC standard.
- **CCS2**: combined AC/DC connector with IEC 61851/ISO 15118 communication, widespread in Europe and India.
- **GB/T**: the Chinese AC and DC standard.
- Customised protocols serve fleets and special equipment.

## Battery pack engineering
- Cells are grouped into modules and then a pack inside a sealed battery box.
- Bus bars carry current with low contact resistance and matching thermal expansion; fuses, contactors and a service disconnect provide protection.
- Pack design fixes voltage/capacity, cooling, crash structure and ingress protection (IP rating).

## Sensors, sensing and safety standards
- Sensed quantities: cell voltage, pack current (shunt or Hall), temperature (NTC), isolation resistance, impact, and state of charge/health.
- Standards such as IEC 62660, ISO 6469 and UN 38.3 cover performance, safety and transport.
- Thermal-runaway mitigation relies on venting, materials choice and BMS detection.

## Power electronics and thermal management
- Losses in inverters and converters are conduction plus switching losses, dissipated as heat.
- Cooling options: air, liquid (water-glycol) and refrigeration for the pack.
- Thermal management keeps junction temperatures safe, extending life and allowing higher power density.

## Quick self-check
1. What is the advantage of SVPWM over sinusoidal PWM? - About 15% better DC-bus utilisation with lower harmonic distortion.
2. What does \(i_q\) control in FOC? - Motor torque, while \(i_d\) controls flux.
3. Why is battery pack thermal management important? - It limits thermal runaway risk and slows ageing, keeping performance and life.
