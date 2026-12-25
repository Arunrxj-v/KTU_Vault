# Electric Drives And Control (RAT304) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 4 covers DC-to-AC inversion and the modulation methods used to control output voltage and frequency. It compares voltage-source and current-source inverters and develops the three-phase bridge as the building block of AC motor drives.

## Inverter basics

An inverter converts DC to AC by switching devices in a bridge. A voltage-source inverter (VSI) holds a stiff DC voltage (large capacitor), while a current-source inverter (CSI) feeds a stiff DC current (large inductor).

**Past KTU question:** Differentiate CSI and VSI.

- VSI: output voltage waveform is defined by switching, current depends on load; simple, common in induction-motor drives; needs feedback diodes for reactive loads.
- CSI: output current is defined, voltage depends on load; better short-circuit protection, needs commutation at turn-off, suits high-power drives.

**Past KTU question:** Describe the working of a single-phase full-bridge voltage-source inverter with R load using necessary diagrams.

Four switches in an H-bridge produce a square wave: +Vdc when S1 and S4 conduct, −Vdc when S2 and S3 conduct. For a resistive load the current follows the voltage. RMS output is Vdc and the fundamental peak is 4Vdc/π. With an inductive load, freewheeling diodes return the reactive current.

## Three-phase bridge inverter

**Past KTU question:** Explain the working of a 3-phase bridge inverter with R load and 120° conduction mode using circuit diagram and waveforms.

Six switches, each conducting 120° with 60° intervals between phase commutations. Three switches conduct at a time (two from one group, one from the other). Phase voltages are stepped waveforms with RMS value √(2/3)·Vdc and line voltages of amplitude Vdc. The output has significant low-order harmonics (5th, 7th, 11th…), which is why PWM is preferred.

## Voltage control

**Past KTU question:** Describe voltage control in inverters / compare methods to control output voltage of inverter.

- Variable DC input: vary the source with a controlled rectifier or chopper.
- Series/parallel switching of inverter units.
- Pulse-width modulation: vary the pulse widths while the DC link is fixed.
- Phase displacement of two inverters.

PWM is the most flexible because it controls voltage and frequency together and shapes the harmonic spectrum.

## PWM

**Past KTU question:** Outline the concept of pulse width modulation and brief single pulse width, multiple pulse width and sine PWM with necessary graphs.

PWM switches the bridge on and off at a high frequency; the duty cycle sets the average (fundamental) output voltage.

- Single-pulse PWM: one pulse per half cycle of width 2d; the fundamental amplitude is proportional to sin(d), with strong low-order harmonics.
- Multiple-pulse PWM: several equal pulses per half cycle; harmonics move to higher orders around the pulse frequency.
- Sinusoidal PWM: a sine reference compared with a triangular carrier; the pulse widths follow the sine, so the fundamental is proportional to the modulation index ma = Vr/Vc and the dominant harmonics appear near the carrier frequency.

**Past KTU question:** Discuss sinusoidal PWM control.

In sine PWM the reference is sinusoidal at the desired output frequency and the carrier is triangular. The modulation index controls the output voltage (linear range up to ma = 1), and the frequency ratio mf = fc/fr decides where the harmonics appear. Over-modulation gives higher voltage but more distortion.

**Past KTU question:** Compare single-pulse width and multiple-pulse width modulation.

Single-pulse has one wide pulse per half cycle: simple switching, low switching loss, but poor harmonic performance. Multiple-pulse has many narrower pulses: better harmonic spectrum and easier filtering, but higher switching losses and more complex control.

**Past KTU question:** Identify the advantages of PWM inverters.

- Simultaneous voltage and frequency control.
- Lower low-order harmonics and smoother motor torque.
- High input power factor with a diode front end.
- Simple, efficient power stage; easy digital implementation.

**Exam tip:** Draw the carrier and reference on the same axes, then sketch the resulting output waveform; label ma and mf.

## Quick self-check

1. What is the fundamental peak of a single-phase square-wave inverter? Answer: 4Vdc/π.
2. What does the modulation index control in sine PWM? Answer: the fundamental output voltage.
3. Why do VSI drives need feedback diodes? Answer: to carry reactive load current when the switches turn off.
