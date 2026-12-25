# Electric Drives And Control (RAT304) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 2 covers the power semiconductor devices used in drives: the thyristor (SCR), its characteristics and triggering, protection and isolation, plus the power BJT. These devices switch the power flow that the DC and AC drive circuits in later modules control.

## Thyristor characteristics

**Past KTU question:** With neat graphs, outline the V-I and switching characteristics of thyristors.

The V-I curve has three regions: reverse blocking (small leakage until reverse breakdown), forward blocking (small leakage until forward breakover), and forward conduction (a low-voltage, high-current branch). A gate pulse lowers the forward breakover voltage and turns the device on.

**Past KTU question:** Define latching current and holding current.

- Latching current IL: the minimum anode current, immediately after turn-on with the gate signal removed, that keeps the SCR conducting.
- Holding current IH: the minimum anode current below which a conducting SCR turns off. Usually IL > IH.

The switching characteristics describe turn-on delay, rise time, spread time, and turn-off reverse-recovery time. Device limits include di/dt at turn-on (protected by a series inductor) and dv/dt at turn-off (protected by an RC snubber).

## Firing and turn-on

**Past KTU question:** Summarise the types of firing in SCRs.

- Gate firing (electrical): DC, AC, pulse and high-frequency firing.
- Light triggering: a light pulse on a photosensitive thyristor (LASCR), used in HVDC and high-voltage isolation.
- Forward-voltage triggering and dv/dt triggering: normally avoided as they cause false turn-on.
- Temperature triggering: also an unwanted effect.

**Past KTU question:** Explain the different turn-on methods of SCR.

Gate triggering is the normal method; breakover, light and temperature are also possible. Once on, the gate has no control until the anode current falls below IH.

**Past KTU question:** Sketch the RC triggering circuit for SCR / describe the operation of an R-triggering circuit.

In an R-triggering circuit the gate current is limited by a resistor from the anode supply; the firing angle is fixed and difficult to adjust. Adding a capacitor (RC triggering) gives a phase-shifted gate voltage: the capacitor charges through R, and when its voltage reaches the gate threshold the SCR fires. Varying R changes the firing angle, giving simple phase control.

**Past KTU question:** Explain the gate protection circuits.

A gate is protected by a series resistor to limit current, a diode to block reverse gate voltage, and a capacitor to absorb noise spikes. A shielded twisted gate-cathode pair reduces induced interference; a metal-oxide varistor or RC network clamps overvoltages.

## Isolation

**Past KTU question:** Discuss the different isolation methods used for power semiconductor devices.

- Pulse transformer isolation: magnetic isolation, good for high dv/dt, limited pulse width.
- Optocoupler isolation: LED and phototransistor, cheap, but slower and needs a floating supply.
- Fibre-optic isolation: used at very high voltage, immune to EMI.

Isolation keeps the low-voltage controller safe from the power circuit and separates the gate drives of the upper and lower devices in a bridge.

## Power BJT

**Past KTU question:** Explain the switching characteristics of power BJT.

A power BJT is a current-controlled device. Turn-on delay, rise time, storage time and fall time define the switching losses. It needs a continuous base current while on, has a quasi-saturation region and is prone to secondary breakdown. It is protected by a Baker clamp or a base drive that shapes the current during turn-off.

**Past KTU question:** Brief the concept of freewheeling diodes.

A freewheeling (flyback) diode provides a path for inductive current when the main switch turns off, preventing destructive voltage spikes and returning energy to the load. It is essential in choppers, converters and inverter bridges.

**Exam tip:** Sketch the V-I curve with axis labels and mark IL and IH on the conducting branch; definitions alone often miss marks.

## Quick self-check

1. Which current must fall for a conducting SCR to turn off? Answer: the anode current must fall below the holding current.
2. Why is a snubber used? Answer: to limit dv/dt and absorb switching energy.
3. Give one advantage of optocoupler isolation. Answer: simple and cheap isolation between control and power circuits.
