# Analysis Of Power Electronic Circuits (EET396) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Power electronics converts electrical energy by switching semiconductor devices between fully on and fully off states. This module describes the main devices, their characteristics, and the switching principles - losses, commutation and drivers - on which every converter is built.

## Power semiconductor devices
- **Power diode:** uncontrolled; conducts when forward-biased; fast-recovery types for high frequency.
- **Thyristor (SCR):** turned on by a gate pulse, turns off only when current falls below the holding current (line commutation).
- **MOSFET:** voltage-controlled, fast, good at lower voltages and high frequency.
- **IGBT:** combines a MOSFET gate with BJT conduction - the workhorse of medium and high-power converters.
- **GTO and IGCT:** gate turn-off devices for very high power.
- Wide-bandgap devices (SiC, GaN) switch faster and tolerate higher temperatures than silicon.
- An ideal switch has zero voltage when on and zero current when off; real devices have conduction drop and switching transitions.

**Exam tip:** Know the ideal switch states and their V-I relationship: on (v = 0), off (i = 0).

## Static characteristics
- Diode: forward drop ≈ 0.7 V for silicon, reverse saturation current, breakdown voltage.
- SCR: latching and holding currents, gate sensitivity, dv/dt and di/dt limits.
- MOSFET: Rds(on), body diode, gate charge.
- IGBT: saturation voltage Vce(sat), tail current.
- Compare on-state loss, switching speed, voltage/current ratings and drive requirements.

## Switching losses and thermal design
- Conduction loss Pc = Vf·Io·D (or Io²·Rds(on)·D).
- Switching loss ≈ ½·V·I·(ton + toff)·fs - proportional to switching frequency.
- Heat is removed by a heatsink: Tj = Ta + P·(Rth_jc + Rth_ca).
- The safe operating area (SOA) must be respected.

## Commutation and drivers
- Natural (line) commutation in AC-fed thyristor circuits.
- Forced commutation: resonant, auxiliary or self-commutation with fully controlled devices.
- Gate drivers isolate and shape pulses; RC snubbers limit dv/dt and absorb switching energy.

## Quick self-check
1. How does a thyristor turn off? - Current falls below the holding current (or forced commutation) and reverse voltage is applied for recovery.
2. Which device suits high-frequency, low-voltage converters? - The MOSFET.
3. Write the switching-loss expression. - ≈ ½ V I (ton + toff) fs.
