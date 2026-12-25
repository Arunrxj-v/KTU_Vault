# Analog Circuits (PCECT303) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the input side of analog design: shaping waveforms with RC networks and diodes, and establishing a stable DC operating point for BJT and MOSFET stages. The small-signal behaviour studied later depends entirely on the bias point chosen here.

## RC wave-shaping circuits
A first-order RC network is analysed through its step response. The low-pass transfer function is H(jω) = 1/(1 + jωRC), with upper cut-off fH = 1/(2πRC) and bandwidth equal to fH. For a unit step, vO = 1 − e^(−t/RC); the 10–90% rise time is tr = 2.2RC, and rise time × bandwidth ≈ 0.35. The high-pass circuit has H(jω) = jωRC/(1 + jωRC), with lower cut-off fL = 1/(2πRC), and its step response decays as e^(−t/RC).

When RC is much smaller than the pulse width, the high-pass output approximates the derivative of the input (differentiator); when RC is much larger than the pulse width, the low-pass output approximates the integral (integrator).

**Exam tip:** Remember tr = 2.2RC and the 0.35 relationship; numerical questions usually combine them.

## Diode clipping and clamping
A clipper removes a portion of the waveform above or below a reference. In a shunt clipper the diode conducts through a bias source and clips at Vbias ± VD; series clippers place the diode in the signal path. A clamper (DC restorer) uses a diode, capacitor and resistor to shift the whole waveform so that a chosen peak sits at a fixed level, without changing peak-to-peak amplitude. The capacitor charges to the peak difference in the first cycle and then acts as a fixed DC source; the resistor must be large so the capacitor barely discharges during a period.

**Exam tip:** For clampers, first find the capacitor voltage from the diode-on condition, then add it to the input to get the output.

## BJT biasing
Biasing establishes a stable quiescent point (ICQ, VCEQ) so the transistor stays in active mode throughout the signal swing. The DC load line is VCE = VCC − ICRC, and the operating point should lie near its middle for maximum symmetrical swing. Fixed bias gives IB = (VCC − VBE)/RB, IC = βIB and VCE = VCC − ICRC; it is simple but strongly β- and temperature-dependent. Voltage-divider bias is preferred: VB ≈ VCC R2/(R1 + R2), VE = VB − VBE, IE = VE/RE, IC ≈ IE, and VCE = VCC − IC(RC + RE). Stability requires R1||R2 ≪ (β + 1)RE, typically by a factor of ten.

Design steps: choose VE ≈ 0.1 VCC and ICQ, set RE = VE/IE, choose R2 ≤ 0.1(β + 1)RE, find R1 from the divider ratio, and select RC for the required VCE.

**Exam tip:** Always check the computed VCE against the load line; a common mistake is assuming active mode without verifying it.

## MOSFET biasing
For an enhancement n-MOSFET the gate bias is set by a divider or by feedback from the drain. In saturation ID = ½kn′(W/L)(VGS − VTH)², and the gate draws essentially no DC current. The operating point must satisfy VDS > VGS − VTH. A common self-bias arrangement connects the gate to the drain through RG, so VDS sets VGS; solve the resulting quadratic and choose the physically valid root.

**Exam tip:** After finding ID, verify the assumed region; if VDS < VGS − VTH, redo the calculation in the linear region.

## Quick self-check
1. What is the rise time of a first-order RC low-pass circuit? tr = 2.2RC.
2. What is the purpose of clamping? To shift a waveform's DC level without changing its peak-to-peak amplitude.
3. Why is voltage-divider bias more stable than fixed bias? It fixes IE almost independently of β when the divider is stiff.
