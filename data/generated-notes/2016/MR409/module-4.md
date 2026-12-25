# Micro Electro Mechanical Systems (MR409) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Packaging is often the hardest part of MEMS: it must protect delicate moving parts while letting them sense the environment. This module covers the key design and packaging considerations, wafer-level and die-level packaging, hermetic sealing, calibration, die attach and bonding, interconnections, and the properties of packaging materials.

## Key design and packaging considerations
- **Wafer stack thickness:** die height and form factor are set by bonded wafer stacks; thinning is constrained by mechanical strength.
- **Wafer dicing concerns:** blades can damage released structures; protective coatings or dicing-before-release strategies are used.
- **Thermal management:** heat removal and temperature gradients (CTE mismatch stresses).
- **Stress isolation:** package-induced stress distorts sensitive beams/membranes - use compliant mounts or stress-free die attach.
- **Protective coating and media isolation:** the moving structure must survive the environment while the sensing surface remains exposed (e.g. parylene coatings, selective sealing).

## Wafer-level and die-level packaging
- **Wafer-level packaging (WLP):** capping and sealing are done while still in wafer form - high throughput, low cost per die; includes glass-frit or anodic bonding of a cap wafer, and TSVs for electrical feedthrough.
- **Die-level packaging:** each die is handled and packaged individually - flexible, but slower and costlier.
- **Hermetic packaging:** a sealed cavity filled with inert gas or vacuum, with low moisture and leak rate, protecting moving parts and preventing stiction/corrosion. Non-hermetic alternatives use getters and organic seals for lower-cost applications.

## Calibration and compensation
- Trimming during manufacture (laser or electrical) and electronic compensation of offset, gain and temperature drift.
- Calibration at final test with known stimuli (pressure, acceleration, flow).
- Digital compensation inside an integrated ASIC is common in commercial sensors.

## Die attach and bonding processes
- **Die attach:** solder alloys (e.g. Au-Sn eutectic, Sn-Pb), conductive or insulating epoxy adhesives, and glass frit. Trade-offs: thermal conductivity, induced stress, outgassing, temperature budget.
- **Bonding processes using solder alloy:** eutectic bonding forms a metal seal at moderate temperature.
- **Organic adhesive bonding:** low temperature and cheap, but less hermetic.
- Other bonding methods: anodic bonding (glass to silicon at ~400 °C with a voltage), silicon fusion bonding (high temperature), adhesive bonding.

**Exam tip:** Compare anodic, eutectic and adhesive bonding by temperature, hermeticity and application.

## Wiring and interconnections
- **Wire bonding:** fine gold or aluminium wire connected by ultrasonic/thermosonic ball or wedge bonding - mature but needs area and pads.
- **Flip chip bonding:** solder bumps connect the die face-down to the substrate - shortest interconnect, high density, small footprint.
- **Microfluidic interconnections:** fluid ports, tubing and seals must be integrated for lab-on-chip devices.

## Packaging material properties
- **Mechanical:** coefficient of thermal expansion (CTE), modulus and fracture toughness - matching CTE to the die minimises stress.
- **Moisture penetration:** permeability and hygroscopic swelling; moisture can cause corrosion or stiction.
- **Interfacial adhesion:** delamination resistance between layers.
- **Thermal:** conductivity for heat removal.
- **Chemical:** resistance to process fluids and the environment.
- **Electrical:** insulation, dielectric constant, conductivity where required.

## Quick self-check
1. Why is hermetic packaging important for MEMS? - It keeps moisture and particles out, preventing stiction, corrosion and drift in moving microstructures.
2. What is wafer-level packaging? - Sealing/capping performed on the whole wafer before dicing, reducing cost per device.
3. Name three die-attach methods. - Solder alloy, organic adhesive epoxy, glass frit.
