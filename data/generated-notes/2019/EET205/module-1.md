# ANALOG ELECTRONICS (EET205) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module reviews the bipolar junction transistor and the two standard biasing schemes, then develops the common-emitter and emitter-follower amplifiers using the h-parameter model. It finishes with power amplifiers, comparing class A, B, AB, C and D operation and deriving the maximum efficiency of class B.

## Bipolar Junction Transistor Review and DC Biasing
In the active region \(I_C=\beta I_B\) and \(I_E=(\beta+1)I_B\), with \(V_{BE}\approx0.7\) V for silicon.
- Base bias: \(I_B=(V_{CC}-V_{BE})/R_B\), \(I_C=\beta I_B\). Simple, but the Q-point depends strongly on β.
- Voltage-divider bias: \(V_B=V_{CC}R_2/(R_1+R_2)\), \(V_E=V_B-V_{BE}\), \(I_E=V_E/R_E\), \(I_C\approx I_E\). Stable against β and temperature changes when \(R_E\) is large and the divider current is much larger than \(I_B\).

## Common-Emitter Amplifier - AC Concepts
Coupling capacitors block DC but pass the AC signal; the emitter bypass capacitor shorts \(R_E\) at signal frequencies, raising the gain. To draw the AC equivalent circuit, set DC sources to zero (ground), short coupling and bypass capacitors, and replace the transistor by its small-signal model.

## Amplifier Gain and Impedances Using h-Parameters
The hybrid model uses \(h_{ie}\) (input impedance), \(h_{fe}\) (current gain), \(h_{re}\) (reverse voltage feedback) and \(h_{oe}\) (output admittance).
- Voltage gain: \(A_v=-h_{fe}(R_C||R_L)/h_{ie}\)
- Current gain: \(A_i\approx h_{fe}\)
- Input impedance: \(Z_{in}\approx h_{ie}\); output impedance: \(Z_{out}\approx1/h_{oe}\parallel R_C\)
The negative sign shows the 180° phase inversion of the CE stage.
**Exam tip:** Draw the AC equivalent circuit first; most gain errors come from forgetting to short the bypass capacitor.

## Emitter Follower Amplifier
The collector is at AC ground and the output is taken from the emitter. Voltage gain is slightly below 1, input impedance is high, output impedance is low and current gain is high - useful as a buffer between a high-impedance source and a low-impedance load.

## Power Amplifiers
The AC load line passes through the Q-point with slope \(-1/R_{ac}\) and limits the output swing.
- Class A conducts for the full 360°; maximum efficiency is 25% with a resistive load and 50% with transformer coupling.
- Class B conducts for 180°; two complementary devices give push-pull operation. With peak output voltage \(V_p\) and current \(I_p=V_p/R_L\): \(P_o=V_p^2/(2R_L)\), \(P_{dc}=\frac{2}{\pi}V_{CC}I_p\), so \(\eta=\frac{\pi}{4}\frac{V_p}{V_{CC}}\), with maximum \(\eta=\pi/4\approx78.5\%\).
- Class AB biases both devices slightly on to remove crossover distortion.
- Class C is highly efficient for tuned RF loads; class D switches the devices and is very efficient.

## Quick self-check
1. Why is voltage-divider bias preferred over base bias?
   *The Q-point is almost independent of β and temperature.*
2. What is the maximum efficiency of a transformer-coupled class A amplifier?
   *50%.*
3. What is the maximum efficiency of a class B push-pull amplifier?
   *π/4, about 78.5%.*
