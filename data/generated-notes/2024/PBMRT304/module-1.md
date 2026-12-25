# Analog Electronics (PBMRT304) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the BJT as an amplifier and as a power stage, the JFET and MOSFET, the UJT, and a brief look at power-supply and UPS/SMPS systems.

## BJT operating point and CE amplifier
- The DC operating point (Q-point) sets collector current and collector-emitter voltage: IC ≈ β IB, VCE = VCC − IC RC.
- The load line joins VCE = VCC (cut-off) and IC = VCC/RC (saturation); the Q-point lies on it.
- In the common-emitter configuration the input is at the base and the output at the collector; it gives voltage and current gain with a 180° phase inversion.
- Input characteristics: IB versus VBE at constant VCE. Output characteristics: IC versus VCE at constant IB.
- Current amplification factors: α = IC/IE (common base), β = IC/IB (common emitter), γ = IE/IB (common collector), with **β = α/(1 − α)** and α = β/(1 + β).

**Exam tip:** Be able to draw the load line and mark cut-off, saturation and the Q-point on the output characteristics.

## Power amplifiers
Classified by the portion of the input cycle the device conducts:
- Class A: conducts for the whole cycle; distortion is low but maximum efficiency with a resistive load is only 25% (50% with transformer coupling).
- Class B: conducts for half a cycle; push-pull pairs give a maximum theoretical efficiency of 78.5%.
- Class AB: conducts slightly more than half a cycle; reduces crossover distortion.
- Class C: conducts for less than half a cycle; highest efficiency, used in RF with tuned loads.
Efficiency η = (AC output power)/(DC input power). For Class B push-pull, Pac(max) = VCC²/(8RL) and Pdc = (2/π) VCC IC.

## JFET and MOSFET
- JFET: a reverse-biased gate-channel junction controls the channel; the transfer characteristic follows ID = IDSS (1 − VGS/VP)²; it is normally ON (depletion).
- MOSFET: insulated gate; enhancement type is normally OFF and needs VGS above a threshold; depletion type is normally ON. Both n- and p-channel versions exist.
- Comparison of BJT and FET: BJT is current-controlled and bipolar with low input impedance; FET is voltage-controlled and unipolar with high input impedance.

## UJT
A UJT is a three-terminal device (emitter plus two bases) with a single p-n junction. Its interbase resistance RB1 + RB2 shows the intrinsic stand-off ratio η = RB1/(RB1 + RB2).
- Characteristics: ohmic region, peak point (VP = η VBB + VD), negative-resistance region, valley point.
- Working: when the emitter voltage exceeds VP, the junction conducts and the emitter-base-1 resistance drops - useful for triggering.
- Application: relaxation oscillator for SCR triggering, timers.

## Online and offline UPS and SMPS
- Online UPS: the load always runs through the inverter from the rectifier/battery; ideal protection, higher loss. Offline UPS: the load runs directly from mains and switches to the inverter on failure; lower cost, small transfer time. Line-interactive sits between them.
- SMPS: rectifies the input, switches it at high frequency through a transformer, then rectifies and filters the output; feedback adjusts duty cycle. It is compact and efficient compared with linear supplies, but generates switching noise.

## Quick self-check
1. Relate β and α. - β = α/(1 − α).
2. Maximum efficiency of a Class B push-pull stage? - About 78.5% in theory.
3. Why is a UJT useful as a trigger? - Its negative-resistance region produces a sharp voltage drop that fires SCRs.
