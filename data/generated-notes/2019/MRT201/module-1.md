# Electrical Machines & Drives (MRT201) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the two foundational machines of electrical engineering: DC machines and transformers. It develops their construction, EMF equations, operating characteristics, torque and power relations, transformer testing and losses, with simple numericals.

## DC machines: essential parts
- **Field/stator:** poles with field windings create the main flux (or permanent magnets).
- **Armature/rotor:** carries the armature winding where EMF is induced.
- **Commutator and brushes:** convert AC in the armature to DC at the terminals (a mechanical rectifier).
- **Yoke, end shields, bearings.**

**EMF equation:** E = (P·φ·N·Z)/(60·A) volts, where P poles, φ flux per pole (Wb), N speed (rpm), Z conductors, A parallel paths. Compact form: E = k·φ·ω.

**Torque equation:** T = 0.159·φ·Ia·Z·P/A (N·m), i.e. T ∝ φ·Ia. Power: P = E·Ia = T·ω.

## DC generators
Working principle: as the armature rotates in the magnetic field, EMF is induced in the conductors (Faraday's law), and the commutator makes the terminal output unidirectional.

Types by excitation: separately excited, shunt, series and compound (cumulative/differential).

**No-load and load characteristics:** the magnetisation curve (E0 vs If at rated speed) shows saturation; the external characteristic (Vt vs IL) shows voltage droop with load due to armature reaction and the armature resistance drop. Shunt generators suit general lighting, series generators boosters, and compound generators good voltage regulation.

**Exam tip:** label the three characteristic curves (open-circuit, internal, external) and explain the cause of droop - a typical 9-mark question.

## DC motors
Working principle: a current-carrying conductor in a magnetic field experiences a force (F = B·I·l), producing torque; the armature spins.

**Back EMF:** as the armature rotates it induces an EMF opposing the supply: Eb = V - Ia·Ra, hence Ia = (V - Eb)/Ra. It self-regulates the motor's current draw.

Types: shunt (constant speed), series (high starting torque), compound. Speed relation N ∝ (V - IaRa)/φ.

**Torque and power:** T ∝ φ·Ia; mechanical power P = Eb·Ia = T·ω.

Simple numerical: V = 220 V, Ra = 0.5 Ω, Ia = 20 A gives Eb = 220 - 10 = 210 V.

## Transformers: working and construction
A transformer transfers electrical energy between two windings linked by a mutual magnetic flux, at constant frequency, without moving parts. An alternating primary voltage sets up an alternating core flux that induces an EMF in the secondary.

**Construction:** core type (winding around limbs) and shell type (core surrounds the winding). Laminated silicon steel reduces eddy-current and hysteresis losses.

**EMF equation:** E = 4.44·f·φm·N (RMS), where φm is peak flux and N turns. **Turns ratio:** V1/V2 = N1/N2 = a.

## Ideal transformer, testing and losses
An ideal transformer has no winding resistance, no leakage flux, no core loss and no magnetising current - so V1/V2 = N1/N2 and input VA equals output VA.

**Tests:**
- **Open-circuit (no-load) test:** on the LV side with the HV side open; gives core (iron) losses and the magnetising branch.
- **Short-circuit test:** on the HV side with the LV side shorted; gives copper losses and leakage impedance.
- **Load test:** gives efficiency and regulation directly.

**Losses:** copper losses (I²R, vary with load²) and core losses (hysteresis + eddy current, constant at constant voltage). Efficiency η = output/(output + losses).

**Exam tip:** numericals on turns ratio, no-load current and full-load efficiency are common - know Pcore = V·I0·cosφ0 from the OC test.

## Quick self-check
1. Write the DC machine EMF equation. E = PφNZ/60A.
2. Why is back EMF important? It limits armature current and converts electrical into mechanical power.
3. What does the short-circuit test give? Copper losses and leakage impedance.
