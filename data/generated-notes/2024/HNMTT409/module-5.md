# Micro Mechatronic Systems (HNMTT409) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Making micro-mechatronic systems requires semiconductor fabrication and specialised packaging, while applications show why the effort pays. This module covers processes, integration and real uses.

## Fabrication Processes
MEMS fabrication borrows from IC processing.
- Lithography transfers patterns; deposition by CVD, sputtering or evaporation adds layers.
- Etching may be wet and isotropic, or deep reactive ion etching for high-aspect-ratio structures.
- Bulk micromachining patterns the substrate; surface micromachining builds on sacrificial layers.
- Wafer bonding (anodic, fusion, eutectic) creates sealed cavities and multi-wafer stacks.
- Process design kits and design rules constrain which geometries can be fabricated reliably.
- Etch selectivity and aspect-ratio-dependent etch rates complicate process control; yield learning determines commercial viability.

## Packaging and Integration
Packaging is often the dominant cost.
- Requirements include mechanical protection, media access (pressure ports, fluid channels), electrical interconnect and thermal path.
- Media-compatible materials must survive the operating environment.
- Wafer-level packaging and through-silicon vias improve size and performance.
- Stress from packaging shifts sensor offsets, a major calibration challenge.
- ASIC co-integration versus hybrid assembly trades cost against performance.

## Modelling and Simulation
Predictive models shorten design cycles.
- Lumped-element models (mass-spring-damper) capture resonant behaviour: m x'' + c x' + k x = F.
- Finite-element analysis handles coupled electro-thermo-mechanical fields.
- Equivalent-circuit models connect domains.
- Model validation against measurements is essential before fabrication.
- Damping is often the least certain parameter and must be identified experimentally.

## Applications and Case Studies
Micro-mechatronic systems appear widely.
- Consumer: accelerometers and gyroscopes in phones, MEMS microphones, autofocus.
- Automotive: pressure and inertial sensors, tyre-pressure monitoring, LiDAR.
- Biomedical: lab-on-chip, implantable sensors, micro-dosing pumps.
- Industrial and robotics: micro-manipulation, optical switches, RF MEMS.
- Optical MEMS for displays and switches illustrates high-volume commercialisation.
- Automotive qualification demands wide temperature range and long lifetime.

## Quick self-check
1. **Why is packaging a major MEMS cost?** It must protect the device while exposing it to the measured medium and managing stress.
2. **What is the difference between bulk and surface micromachining?** Bulk patterns the substrate; surface builds structures on sacrificial layers.
3. **Write the lumped resonator equation.** m x'' + c x' + k x = F.
