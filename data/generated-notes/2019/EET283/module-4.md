# Introduction To Power Engineering (EET283) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces the machines that convert between mechanical and electrical energy - DC machines, induction motors and synchronous machines - and the way loads consume power. Understanding their operating principles makes the rest of the power system understandable.

## DC machines
- Construction: field winding, rotating armature, commutator and brushes.
- Motor: E = V − IaRa, and torque T = kφIa.
- Generator: E = V + IaRa.
- Speed is controlled by armature voltage or field flux; the series motor has high starting torque, while the shunt motor runs at nearly constant speed.

## Induction motors
- A three-phase stator winding creates a rotating magnetic field at synchronous speed Ns = 120f/p.
- The rotor turns slightly slower: slip s = (Ns − N)/Ns.
- Torque is produced by induction in the rotor; the torque-slip curve peaks at the breakdown torque.
- Starting methods: direct-on-line, star-delta, autotransformer, rotor resistance (wound rotor) and soft starter.
- Robust and cheap - the industrial workhorse.

**Exam tip:** Slip is near zero at no load and equals 1 (100%) at standstill.

## Synchronous machines
- Running speed is locked to frequency: Ns = 120f/p.
- Used as generators in every large power plant; also as motors and synchronous condensers.
- Field excitation controls reactive power: an over-excited machine supplies Q, an under-excited one absorbs it.

## Loads and load characteristics
- Domestic, commercial and industrial loads differ in size, timing and power factor.
- Motor loads are inductive and dominate reactive demand; heaters and lamps are mostly resistive.
- Demand factor = maximum demand / connected load; diversity factor = sum of individual maxima / maximum demand.
- Tariffs (flat, block, two-part) charge for both energy (kWh) and demand (kW or kVA).

## Machine losses and efficiency
- Copper loss (I²R), core loss (hysteresis and eddy current) and mechanical loss (friction, windage).
- Efficiency η = output / (output + losses).
- Large transformers and motors exceed 90%; small machines are lower.

## Quick self-check
1. Define slip. - s = (Ns − N)/Ns.
2. Which machine is used for large-scale generation? - The synchronous generator.
3. What does a two-part tariff charge for? - A fixed demand charge plus a running energy charge.
