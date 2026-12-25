# ANALOG ELECTRONICS (PBEET304) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 1 reviews the bipolar junction transistor and the DC biasing methods that set its quiescent point, then develops the common-emitter amplifier and emitter follower using AC equivalent circuits and h-parameters. The second half covers power amplifiers, from Class A to Class D.

## Review of the bipolar junction transistor
- Three-terminal, two-junction device (base-emitter, base-collector), NPN or PNP.
- Active region: IC = βIB, IE = (β + 1)IB, α = β/(β + 1).
- Saturation: both junctions forward biased; cutoff: both reverse biased.

**Exam tip:** Classify the region from the junction voltages, then compute the Q-point from IC = βIB.

## DC biasing - base bias
- Single resistor RB from VCC to base (fixed bias).
- IB = (VCC − VBE)/RB, IC = βIB, VCE = VCC − ICRC.
- The Q-point is proportional to β, so it drifts with temperature and device replacement.

## Voltage divider bias
- VB ≈ VCC·R2/(R1 + R2), VE = VB − VBE, IE = VE/RE, IC ≈ IE.
- VCE = VCC − IC(RC + RE).
- Almost independent of β - the standard bias circuit.

**Exam tip:** Use the Thevenin equivalent to show IB = (VTH − VBE)/(RTH + (β + 1)RE).

## Common emitter amplifier - AC concepts
- The AC signal rides on the Q-point; DC sources are set to zero.
- Coupling capacitors Cin and Cout pass the signal but block DC, isolating stage biases.
- CE shorts RE at signal frequency, raising gain to about RC/re (hfe·RC/hie); without it, gain falls to roughly RC/(re + RE).

## CE AC equivalent circuit and amplifier gain
- Replace the BJT by its h-parameter two-port (hie, hfe, hre, hoe).
- Zi = RB ∥ hie, Zo = RC ∥ 1/hoe.
- Av ≈ −hfe(RC ∥ RL)/hie (neglecting hre); Ai ≈ hfe·RB/(RB + hie).

## h-parameter calculations of gains and impedances
- vbe = hie·ib + hre·vce and ic = hfe·ib + hoe·vce.
- Units: hie in ohms, hfe and hre dimensionless, hoe in siemens.
- Exact gain: Av = −hfe·RL′/(hie + (hie·hoe − hfe·hre)RL′), with RL′ = RC ∥ RL.

## Emitter follower amplifier
- Output at the emitter, collector at AC ground: no inversion, gain slightly below 1.
- High input, low output impedance - a buffer.
- Zi = RB ∥ [hie + (1 + hfe)RE], Zo ≈ RE ∥ (hie + Rs)/(1 + hfe).

## Power amplifiers - AC load line
- Passes through the Q-point with slope −1/Rac.
- Maximum swing = min(ICQ·Rac, VCEQ); beyond it the output clips.

## RC coupled amplifiers
- Coupling capacitors link stages; simple, cheap, good midband response.
- Gain falls at low frequency (coupling/bypass capacitors) and high frequency (device capacitances).

## Transformer coupled Class A amplifiers
- The transformer matches the load and keeps DC out of it.
- Maximum theoretical efficiency is 50%; bulky, with poor low-frequency response.

## Class B amplifiers - derivation of efficiency
- Two devices conduct on alternate half cycles; Q-point at cutoff.
- With peak output Vp: Po = Vp²/(2RL), Pdc = (2/π)VCC(Vp/RL).
- η = Po/Pdc = (π/4)(Vp/VCC), reaching 78.5% at Vp = VCC.

**Exam tip:** Remember the two ingredients: Po = Vp²/(2RL) and Pdc = (2/π)VCC·Ip.

## Class AB amplifiers
- Slightly forward-biased (diodes or VBE multiplier), so both devices carry a small quiescent current.
- Removes most crossover distortion; efficiency between Class A and B.

## Class C and Class D amplifiers
- Class C conducts for less than a half cycle and relies on a tuned load; efficiency above 90%, used in RF.
- Class D switches devices on and off (PWM): near-100% theoretical efficiency, 80-95% practical, used in audio.

## Quick self-check
1. Why is voltage divider bias relatively β-independent? - The base potential is fixed, so IE = (VB − VBE)/RE is set mainly by RE.
2. What does the emitter bypass capacitor do? - It shorts RE at signal frequency and increases the AC gain.
3. Maximum theoretical efficiency of Class B? - η = (π/4) × 100% ≈ 78.5%.
