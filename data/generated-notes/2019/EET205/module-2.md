# ANALOG ELECTRONICS (EET205) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers field-effect transistors and their amplifiers, the frequency response of amplifiers, feedback, and oscillator circuits. It moves from JFET and MOSFET structure and biasing to the bandwidth limits set by capacitances, then applies negative feedback and the Barkhausen criterion to practical oscillator designs.

## JFET - Construction, Biasing and Common-Source Amplifier
The JFET is a voltage-controlled device: the gate-source voltage controls the channel width. Pinch-off occurs at \(V_{GS(off)}\) (also written \(V_P\)), and the transfer characteristic is \(I_D=I_{DSS}\left(1-\frac{V_{GS}}{V_P}\right)^2\).
- Self-bias: \(V_{GS}=-I_D R_S\).
- Voltage-divider bias fixes \(V_G\) and hence a more predictable Q-point.
- Common-source amplifier: \(A_v=-g_m(R_D||R_L)\), with \(g_m=\frac{2I_{DSS}}{|V_P|}\left(1-\frac{V_{GS}}{V_P}\right)\). High input impedance and 180° phase inversion.

## MOSFET - Construction and Types
- D-MOSFET (depletion): an n-channel exists at \(V_{GS}=0\); \(V_{GS}\) can be negative (depletion) or positive (enhancement).
- E-MOSFET (enhancement): no channel until \(V_{GS}>V_T\); \(I_D=k(V_{GS}-V_T)^2\).
- CMOS pairs one p-channel and one n-channel device; one is on at a time, so static power is almost zero.

## Amplifier Frequency Response
- Midband gain is flat; each capacitance creates a pole with a \(-20\) dB/decade roll-off and \(-45°\) phase at the cutoff frequency.
- Coupling and bypass capacitors set the low cutoff; transistor junction capacitances set the high cutoff.
- Bandwidth \(=f_H-f_L\); the gain-bandwidth product is roughly constant.
- Miller effect: \(C_{in}=C_{gd}(1+|A_v|)\) dominates the high-frequency response of CE amplifiers.

## Feedback Concepts and Connection Types
Negative feedback reduces gain by \((1+A\beta)\), increases bandwidth, reduces distortion and changes input and output impedances. The four topologies are voltage-series, voltage-shunt, current-series and current-shunt. Series feedback raises input impedance and shunt feedback lowers it; voltage feedback lowers output impedance and current feedback raises it.

## Oscillators
The Barkhausen criterion is loop gain \(A\beta=1\) with a loop phase of 0° or 360°.
- RC phase-shift oscillator: three RC sections give 180° and the amplifier gives another 180°; \(f=\frac{1}{2\pi RC\sqrt{6}}\).
- Wien bridge oscillator: \(f=\frac{1}{2\pi RC}\), and the amplifier gain must be 3.
- Tuned (LC) oscillator: \(f=\frac{1}{2\pi\sqrt{LC}}\) (Hartley uses a tapped inductor, Colpitts a tapped capacitor).
- Crystal oscillator: a quartz crystal has very high Q and stable series/parallel resonances, giving excellent frequency stability.

## Quick self-check
1. What is the Barkhausen criterion?
   *Loop gain of unity with zero (or 360°) phase shift.*
2. Which capacitance dominates a CE amplifier's high-frequency response?
   *The collector-base (Miller) capacitance.*
3. What two points define a JFET's transfer characteristic?
   *\(I_D=I_{DSS}\) at \(V_{GS}=0\) and \(I_D=0\) at \(V_{GS}=V_P\).*
