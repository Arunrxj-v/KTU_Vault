# Autotronics (MRT402) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers active safety and comfort electronics - ABS, ESC, RSC, traction control, adaptive cruise, electric power steering, electronic clutch and suspension, airbags - then extends the same electronic backbone to electric and hybrid vehicle layouts.

## Safety and Comfort Systems

### Antilock Braking System (ABS)
- Wheel speed sensors detect incipient lock-up; the ECU modulates hydraulic pressure through solenoid valves.
- Keeps slip near the optimum (roughly 10-20%) so friction stays high and steering remains possible.
- Cycle: pressure hold - release - reapply.

### Electronic Stability Control (ESC)
- Uses steering angle, yaw rate, lateral acceleration and wheel speeds.
- Detects understeer or oversteer and applies individual brakes plus throttle control to restore the intended path.
- Builds on ABS hardware.

### Roll Stability Control (RSC)
- Monitors roll rate and lateral acceleration; brakes outer wheels and reduces torque when rollover risk is predicted.
- Particularly valuable for high-centre-of-gravity vehicles.

### Traction Control System (TCS)
- Prevents wheel spin during acceleration by braking the spinning wheel and/or cutting engine torque.
- Shares wheel speed sensors with ABS.

### Adaptive Cruise Control (ACC)
- Radar or lidar maintains distance to the vehicle ahead by throttling and braking.
- Typically offers stop-and-go or high-speed operation.

### Electric Power Steering (EPS)
- An electric motor assists the steering column or rack; the ECU maps assist to speed and torque.
- Saves fuel compared with a hydraulic pump and enables lane-keeping integration.

### Electronic Clutch and Suspension
- **Electronic clutch:** an actuator replaces the cable or hydraulic linkage, e.g. for automated manual transmissions.
- **Electronic suspension:** adaptive dampers adjust damping from road, speed and driver-mode inputs.

### Airbags
- Crash sensors trigger a squib that inflates the bag within tens of milliseconds; the bag and seat-belt pretensioners absorb occupant energy.
- Must not deploy in minor impacts; diagnostics continuously monitor the circuit.

## Electric and Hybrid Vehicles

### Electric Vehicle (EV)
- Energy stored in a battery is converted by the motor into mechanical power; there are no tail-pipe emissions.
- Development is driven by efficiency, energy security and emission norms.
- **System layout:** battery pack - battery management system (BMS) - inverter - traction motor - transmission/differential - wheels, plus charger and DC-DC converter.
- **Basic components:** traction battery, motor, power electronics, charger and thermal management.

### Fuel Cell Electric Vehicle
- Hydrogen and oxygen react in a PEM fuel cell to produce electricity, water and heat; the electricity drives the motor.
- Higher energy density than batteries, but hydrogen storage and infrastructure are complex.

### Hybrid Vehicles
- Combine an internal combustion engine with an electric motor to improve efficiency through regenerative braking and engine downsizing.
- **Series hybrid:** the engine only drives a generator; traction is electric.
- **Parallel hybrid:** engine and motor can both drive the wheels through a transmission.
- **CNG-electric hybrid:** compressed natural gas engine plus electric drive, trading infrastructure cost for lower emissions.

**Exam tip:** For a comparison question, tabulate power path, battery size, low-speed efficiency and emissions.

## Quick self-check
1. Which sensors does ESC need? - Steering angle, yaw rate, lateral acceleration and wheel speeds.
2. Series versus parallel hybrid? - Series: engine-generator-electric drive only; parallel: engine and motor can both drive the wheels.
3. What slip level does ABS aim for? - Roughly 10-20%, where braking force and steering are both strong.
