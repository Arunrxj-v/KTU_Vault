# Basics Of Electronics Engineering (EC100) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module opens the course with the evolution of electronics and its impact on industry and society, then familiarizes you with the basic passive and electromechanical components: resistors, capacitors, inductors, transformers, relays and contactors. Understanding their types, specifications, markings and working principles is the foundation for analysing every circuit that follows.

## Evolution of electronics and its impact
Electronics has moved through several eras, each shrinking devices while increasing capability.

- Vacuum tube era: large, power-hungry devices (Lee de Forest's triode, 1906) enabled early radio, amplifiers and computers.
- Transistor era (1947, Bell Labs): smaller, cooler, more reliable - replaced tubes in most applications.
- Integrated circuit era: ICs (Kilby, 1958) packed many transistors on one chip; Moore's law described the doubling of density.
- Current era: VLSI/ULSI with billions of transistors, microcontrollers, and wireless systems.
- Impact: communication, medicine, transport, entertainment, industry automation, and everyday appliances - electronics now underpins nearly every sector.

**Exam tip:** Keep the evolution answer brief and list the three eras (tube → transistor → IC) with one characteristic each.

## Resistors and capacitors
Resistors limit current; capacitors store charge.

- Resistors: fixed (carbon, metal film, wire-wound), variable (potentiometer), special (thermistor, LDR). Unit: ohm (Ω). Specification: resistance, power rating, tolerance, temperature coefficient.
- Colour code: Black 0, Brown 1, Red 2, Orange 3, Yellow 4, Green 5, Blue 6, Violet 7, Grey 8, White 9; third band = multiplier, fourth = tolerance (gold ±5%, silver ±10%). E.g. Brown-Black-Red-Gold = 10 × 100 = 1 kΩ ±5%.
- Capacitors: fixed (ceramic, electrolytic - polarized, polyester), variable, trimmer. Unit: farad (F), commonly µF, nF, pF. Specification: capacitance, voltage rating, tolerance, leakage.
- Capacitor impedance falls with frequency (`Xc = 1/(2πfC)`); resistors behave the same at all frequencies.

**Exam tip:** Memorize the resistor colour code and be able to decode a given band sequence - almost guaranteed to be asked.

## Inductors and transformers
Inductors store energy in a magnetic field; transformers transfer AC between coils.

- Inductor: a coil with inductance L (henry). Voltage `v = L di/dt`; impedance `XL = 2πfL` rises with frequency. Types: air-core, ferrite, iron-core. Specifications: inductance, current rating, Q factor.
- Transformer: two coupled windings on a common core - primary and secondary. Works on mutual induction (`v2/v1 = N2/N1 = i1/i2`), only with AC.
- Types: step-up, step-down, isolation; core types (air, iron, ferrite).
- Applications: power supply voltage conversion, impedance matching, isolation.

**Exam tip:** Explain why a transformer does not work on DC - no changing flux, hence no induced EMF.

## Electromechanical components: relays and contactors
These use an electromagnet to operate mechanical contacts.

- Relay: a small electromagnetic coil closes/opens contacts - an electrically controlled switch. Used for low-power signals controlling high-power loads, isolation, and automation.
- Contactor: a heavy-duty relay for switching motor and mains power; often has multiple main and auxiliary contacts.
- Key parameters: coil voltage/current, contact rating, number of poles, normally-open (NO) and normally-closed (NC) contacts.
- Working: coil energized → magnetic field pulls armature → contacts change state; de-energized → spring returns them.

**Exam tip:** Draw a labeled relay diagram (coil, armature, NO/NC contacts) and compare relay vs contactor by load capacity.

## Quick self-check
1. What is the resistance of a resistor coded Brown-Black-Red-Gold? - 1 kΩ ±5%.
2. Why does a capacitor block DC but pass AC? - Its impedance `1/(2πfC)` is infinite at 0 Hz and decreases as frequency rises.
3. What is the essential difference between a relay and a contactor? - A contactor is designed for high-power (motor/mains) switching; a relay for general low-power control.
