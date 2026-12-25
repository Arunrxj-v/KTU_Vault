# Micro Mechatronic Systems (HNMTT409) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Mechatronics integrates mechanical, electronic, control and software elements into one system, and microsystems shrink them onto chips and packages. This module introduces the concepts, the design process and scaling effects.

## Mechatronics Fundamentals
Mechatronics is the synergistic integration of sensors, actuators, electronics and control.
- A typical system is sensor, signal conditioning, controller, power driver, actuator and plant with feedback.
- Design is concurrent: mechanical, electrical and software constraints interact early.
- Examples include anti-lock brakes, camera autofocus, industrial robots and drones.
- The key idea is function distributed across domains, not a mechanical system with electronics added.

## Microsystems and MEMS
Micro-electro-mechanical systems combine micromachined structures with electronics on a chip.
- Characteristic dimensions are micrometres; surface effects dominate over inertia.
- MEMS devices include accelerometers, gyroscopes, pressure sensors, microphones and mirrors.
- Advantages: small size, low cost in volume, low power and high integration.
- Challenges: packaging, stiction, process variation and calibration.
- MEMS processes reuse CMOS infrastructure, which is why unit costs fall sharply with volume.

## Scaling Laws
Miniaturisation changes the relative importance of physical effects.
- Surface area scales as L^2 and volume as L^3, so surface forces such as adhesion, friction and electrostatics dominate at small L.
- The natural frequency of a mechanical resonator scales as 1/L, rising as devices shrink.
- Heat transfer improves because thermal time constants shrink with L^2.
- Reynolds number falls, making flow laminar at micro scale.
- Capillary and van der Waals forces can dominate gravity, causing stiction during drying and release.

## System Design Process
Micro-mechatronic design proceeds from specification to verification.
- Requirements cover sensing range, bandwidth, resolution, power budget, size, cost and reliability.
- Partitioning decides what is mechanical, electronic or software.
- Co-simulation with multiphysics models precedes fabrication.
- Testing requires calibration and environmental characterisation.
- Verification compares measured performance with the specification at every design stage.

## Quick self-check
1. **Why do surface forces dominate at micro scale?** Area shrinks as L^2 while volume shrinks as L^3, so surface effects outgrow inertia.
2. **Name three MEMS products.** Accelerometers, gyroscopes and pressure sensors.
3. **What is the first design step?** A clear multi-domain requirement specification.

