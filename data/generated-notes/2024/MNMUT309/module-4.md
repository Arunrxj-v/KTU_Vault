# Fundamentals of Electric and Hybrid Vehicles (MNMUT309) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces autonomous driving in the electric-vehicle context: the SAE levels of autonomy, the layout and architecture of autonomous vehicles, the regulatory and ethical questions they raise, current rules, and the role of artificial intelligence.

## Levels of vehicle autonomy (SAE 0-5)
- **Level 0 - No automation:** the driver does everything.
- **Level 1 - Driver assistance:** one system (e.g. adaptive cruise or lane keeping) assists.
- **Level 2 - Partial automation:** systems combine steering and speed control, but the driver must monitor continuously.
- **Level 3 - Conditional automation:** the system drives in defined conditions; the driver must take over when requested.
- **Level 4 - High automation:** full self-driving in a defined domain (geofenced operational design domain); no human needed there.
- **Level 5 - Full automation:** capable everywhere under all conditions; no steering wheel required.

**Exam tip:** memorise the six levels with the "who drives, who monitors" distinction - a classic 3-mark question.

## Layout of autonomous vehicles
An autonomous vehicle (AV) carries a layered sensing suite:
- **Perception:** cameras, LiDAR, radar, ultrasonic sensors, GPS/IMU.
- **Localisation:** HD maps and GNSS matching.
- **Planning:** mission, behaviour and motion planners computing a safe path.
- **Control:** steering, throttle and brake actuators executing commands.
- **Compute:** ECUs or high-performance computers running sensor fusion and AI.

Sensors are placed around the body (front radar, roof LiDAR, mirror cameras) for 360° coverage, with redundant power, braking and steering for safety.

## Overview of autonomous vehicle architectures
Architectures span sense-plan-act pipelines, implemented either as modular stages or end-to-end learned models. Hardware architectures include:
- **Distributed ECUs** per function.
- **Domain controllers** (perception domain, planning domain).
- **Centralised zonal computers** with high-bandwidth sensor links (automotive Ethernet, MIPI).

Software includes ROS-style middleware, real-time operating systems and safety monitors (watchdogs, redundancy, fail-operational design).

## Regulatory and ethical considerations
Ethics questions include the trolley problem in crash decisions, liability when a machine causes harm, privacy of camera data and fairness of algorithms. Legal aspects include the Vienna Convention, driver responsibility at Levels 1-2, type approval, data recording (EDR), and who is liable at Levels 3+ - manufacturer, software supplier or driver.

Safety standards: ISO 26262 functional safety, SOTIF (ISO 21448) for performance limitations, and UL 4600 for autonomous products.

## Current regulations in autonomous vehicles
Regulations are evolving: UNECE R157 (ALKS) permits Level 3 systems on motorways up to 60 km/h in some jurisdictions; parts of the US allow driverless robotaxis; Germany, China and Japan have frameworks for Level 3-4 trials. Key themes: operational design domain, data recording, human-machine interface and cybersecurity (UNECE R155).

**Exam tip:** "Current regulations applicable to autonomous vehicles" - keep it general (type approval, ODD limits, liability, data recording) rather than quoting a statute.

## Role of AI in autonomous vehicles
AI powers perception (CNNs for object and lane detection), sensor fusion, behaviour prediction of other road users, path planning and decision making, and natural-language interaction in the cabin. Machine learning is trained on large datasets and must be validated for edge cases and explainable enough for safety certification. AI also enables fleet learning - improvements uploaded from many vehicles.

## Quick self-check
1. At which SAE level is the driver fully hands-off and eyes-off? Level 4 within its domain; Level 5 everywhere.
2. Name the four architectural layers of an AV. Perception, localisation, planning, control.
3. Give one ethical issue of AVs. Liability and crash-choice algorithms (the trolley problem).
