# POWER ELECTRONICS AND DRIVES (MR404) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces power electronics - its role, comparison with linear electronics, switch behaviour and losses - and surveys power semiconductor devices: power diodes, SCRs, MOSFETs, IGBTs and wide-bandgap devices, with their characteristics and gate-drive requirements.

## Role and motivation of power electronics
Power electronics converts and controls electric power efficiently using semiconductor switches. The motivation is high efficiency, small size, high reliability and low cost. Applications: motor drives, power supplies, UPS, renewable-energy conversion, HVDC, electric vehicles, battery chargers.

## Power electronics versus linear electronics
Linear electronics uses devices in the active region - dissipating energy as heat, with low efficiency but simple circuits. Power electronics uses devices as switches (on/off) - low loss in ideal switches, higher efficiency, but switching ripples require filtering and control.

## Ideal and real switches
- **Ideal switch** - zero resistance when on, infinite resistance when off, instantaneous transitions, no loss.
- **Real switch** - finite on-state voltage drop, leakage current, and switching transitions causing loss.

**Power losses** = conduction loss + switching loss + blocking (leakage) loss. Temperature rise follows from thermal resistance. The **thermal analogy** treats the loss as a current source, thermal resistance as a resistor, and ambient as a reference voltage; heat sinks lower thermal resistance and keep junction temperature below limits.

## Power diodes
Types: line-frequency (rectifier), fast-recovery and Schottky. Static characteristics: forward voltage drop and reverse blocking. Dynamic behaviour: forward recovery and **reverse recovery** - charge stored in the junction must be removed, causing a current spike and extra loss, important in high-frequency circuits. Ratings: average/ RMS current, peak reverse voltage, surge current. **Schottky diodes** have low forward drop and fast switching but limited reverse voltage, used in high-frequency and low-voltage supplies.

## SCR (thyristor)
Symbol: four-layer PNPN device. Structure: anode, cathode, gate. Static characteristics: forward blocking, forward conduction (latching), reverse blocking; latching and holding currents. Turn-on by gate current, forward voltage, dv/dt or temperature; turn-off requires anode current below holding with reverse bias (natural or forced commutation). Ratings: VDRM/VRRM, IT(AV), ITSM, di/dt and dv/dt limits. Gate control: the gate pulse must have sufficient magnitude, rise time and duration to raise current above latching. Gate drive circuits supply synchronised, isolated pulses; isolation via pulse transformers or opto-isolators.

## MOSFET and IGBT
- **MOSFET** - voltage-controlled, fast switching, majority-carrier; characteristics show a resistive on-state and the body diode. Suited to low voltage and high frequency. Gate drive: capacitive, needs charge/discharge current; typical totem-pole driver.
- **IGBT** - combines MOS input with bipolar conduction; lower conduction loss at high voltage, slower than MOSFET. Gate drive with dead time and short-circuit protection.

Device ratings: voltage, current, SOA, junction temperature.

## Wide-bandgap devices
**SiC MOSFET** - high breakdown field, high temperature capability, fast switching; **GaN HEMT** - very high electron mobility, high frequency. Advantages: lower losses, smaller passive components, higher efficiency and temperature tolerance.

**Exam tip:** Reverse recovery of a diode and SCR turn-off are classic short-answer topics; sketch the waveforms and label recovered charge.

## Quick self-check
1. Why is power electronics more efficient than linear electronics? - Devices switch between on/off states, avoiding large voltage-current overlap in the active region.
2. What causes reverse recovery? - Stored minority charge in a conducting diode must be removed when reverse biased.
3. Distinguish MOSFET from IGBT. - MOSFET is a fast majority-carrier voltage-controlled device for lower voltage; IGBT is a hybrid with bipolar conduction for higher voltage and current.
