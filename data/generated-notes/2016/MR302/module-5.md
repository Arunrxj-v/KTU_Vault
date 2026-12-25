# Robotics Engineering (MR302) - Module 5
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers end effectors, industrial applications, mobile robots, and the economics, safety and social issues of robotics.

## End effectors
- Mechanical grippers: two or more fingers, driven electrically, hydraulically or pneumatically. Force must exceed the payload times the friction condition: F_grip >= m (g + a)/mu times a safety factor.
- Vacuum cups: for flat, smooth objects.
- Magnetic grippers: for ferrous parts.
- Adhesive and expandable grippers.
- Tooling: welding torch, spray gun, drill, deburring tool.
Compliance (RCC) helps in insertion tasks. Sensors in the wrist detect slip and force.

## Industrial applications
- Material handling and palletising.
- Welding (spot and arc).
- Spray painting.
- Assembly and electronics manufacturing.
- Machining, grinding and deburring.
- Inspection and quality control (vision).
- Food processing and packaging.

Benefits: productivity, consistent quality, working in hazardous environments, flexibility. Limits: high capital cost, programming effort, safety barriers, and tasks needing dexterity or judgement.

## Mobile robots
- AGVs (automated guided vehicles) follow wires or markers.
- AMRs (autonomous mobile robots) use SLAM (simultaneous localisation and mapping) with laser scanners, cameras and IMUs.
- Wheeled, tracked, legged, aerial (UAV) and underwater robots.
- Navigation: localisation, mapping, path planning (A*, Dijkstra, RRT), obstacle avoidance.
- Applications: warehouses, agriculture, inspection, defence, service robots, medical robots.

## Humanoid and collaborative robots
Humanoids mimic human form for human environments. Cobots are designed to work safely beside people, using force-limited joints, speed-and-separation monitoring and power-and-force limits (ISO/TS 15066).

## Robot economics
Cost justification includes robot price, installation, fixtures, programming, maintenance, and compares with labour cost, cycle time, quality improvement, scrap reduction, payback period and return on investment. Robot density (robots per 10,000 workers) measures adoption.

## Safety and ethics
Safety fences, light curtains, interlock switches, e-stops, and safe speeds. Ethical issues: job displacement, liability for autonomous decisions, weaponisation, privacy in robot-collected data, and human dignity in care robots.

## Future trends
AI and machine learning, soft robotics, exoskeletons, swarm robots, digital twins, cloud robotics, and improved human-robot interaction.

## Quick self-check
1. What condition must a gripper satisfy? - Friction force must exceed payload inertial force with a safety factor.
2. What does SLAM stand for? - Simultaneous localisation and mapping.
3. What is a cobot? - A collaborative robot designed to share workspace safely with humans.
