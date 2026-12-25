# Electronic Devices And Circuits (RAT203) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the semiconductor diode, its non-linear characteristic, and the circuits built from it: clippers, clampers, regulators, and bias-compensation networks. These circuits are the foundation for the amplifier modules that follow.

## PN junction diode
A PN junction forms when p-type and n-type semiconductors meet; diffusion of carriers creates a depletion region and a built-in potential (about 0.7 V for silicon, 0.3 V for germanium).

- Forward bias narrows the depletion region and allows majority-carrier injection; reverse bias widens it and leaves only a small leakage current.
- Shockley equation: I = I_s (e^(V/nV_T) - 1), with V_T ≈ 26 mV at room temperature.
- Reverse breakdown occurs by avalanche or Zener mechanisms.
- Dynamic resistance r_d = nV_T / I_D determines small-signal behaviour.

**Exam tip:** In a conducting silicon diode, assume a 0.7 V drop unless the problem says ideal.

## Clippers and clampers
Clipping circuits remove a portion of the waveform; clamping circuits shift the DC level.

- Series clipper: diode in series with the load; shunt clipper: diode across the load.
- Positive clipper removes the positive peak; negative clipper removes the negative peak; a biased clipper removes at a chosen level.
- Design example: to clip a 10 V peak-to-peak sine at -3 V, use a shunt diode with a 3 V bias in the appropriate polarity and a series resistor; the diode conducts whenever the input is below -3 V.
- Clamper: a diode plus capacitor that adds a DC offset, restoring the peak to zero; the capacitor charges to the peak value and holds it.

**Past KTU question:** Design a circuit to clip an input sinusoidal waveform of 10 Vpp at -3 V level; distinguish between series and shunt positive clippers.

**Exam tip:** Sketch the input and output waveforms on the same time axis - examiners award most marks for the waveform.

## Zener shunt regulator
A Zener diode operating in reverse breakdown maintains a nearly constant voltage.

- For regulation, the current must satisfy I_Z(min) ≤ I_Z ≤ I_Z(max).
- Series resistance: R_s = (V_in - V_Z) / (I_Z + I_L).
- Line regulation measures the change of output for a change of input; load regulation measures the change for a change of load current.
- Zener power dissipation P_Z = V_Z · I_Z.

**Past KTU question:** Analyse the working of a Zener diode shunt regulator with the help of a circuit diagram.

**Exam tip:** Check worst cases: maximum input with minimum load (maximum Zener current) and minimum input with maximum load (Zener may drop out of regulation).

## Bias compensation using diodes
Diode compensation stabilises the operating point of a transistor against temperature.

- A diode (or diode-connected transistor) is placed in the base or emitter circuit so its temperature-dependent voltage drop tracks V_BE.
- If the diode has the same temperature coefficient as the base-emitter junction, the variation of V_BE with temperature is cancelled.
- A thermistor or sensistor can compensate the remaining collector-current drift.
- The technique is used in fixed-bias and voltage-divider circuits.

**Past KTU question:** Explain how bias compensation is done using a diode; draw and explain the circuit for bias compensation using a diode.

**Exam tip:** The compensating diode must be forward biased and thermally coupled to the transistor for best tracking.

## Rectifiers
A rectifier converts AC to DC using diodes.

- Half-wave: one diode, ripple factor 1.21, efficiency about 40%.
- Full-wave centre-tapped: two diodes, ripple factor 0.48, efficiency about 81%.
- Bridge: four diodes, same performance as centre-tapped without a centre tap.
- Filter capacitor reduces ripple: ripple factor ≈ 1/(4√3 f C R_L) for a full-wave supply.

**Exam tip:** Bridge rectifiers are the practical choice because the transformer is not centre-tapped and PIV per diode is halved.

## Quick self-check
1. Write the diode equation. - I = I_s (e^(V/nV_T) - 1).
2. What is the main condition for Zener regulation? - The Zener current must stay within its rated range.
3. What does a clamper do? - It shifts the waveform's DC level without changing its shape.
