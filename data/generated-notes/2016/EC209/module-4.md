# Analog Electronics(Mc) (EC209) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module treats large-signal amplifiers and the switching circuits that generate waveforms. It covers class A, B and C operation with efficiency derivations, then multivibrators built from transistors and the 555 timer. The central themes are the trade-off between linearity and efficiency, and how positive feedback creates astable and monostable behaviour.

## Class A power amplifier
Definition: An amplifier in which the transistor conducts for the entire input cycle.
- The Q-point sits near the middle of the load line; output current flows for 360 degrees.
- Maximum theoretical efficiency is 50% with a transformer-coupled load (25% with a resistive load).
- It has the lowest distortion of all classes, but poor efficiency and high heat dissipation.
- Used in small-signal audio and RF stages where linearity matters.
**Past KTU question:** Explain the operation of class A power amplifier with neat sketches.

## Class B and class AB
Definition: Class B conducts for half the cycle (180 degrees); class AB conducts slightly more.
- Complementary push-pull: NPN and PNP conduct on alternate half-cycles and recombine at the load.
- Efficiency limit: eta = (pi/4)(Vout,peak/Vcc), about 78.5% maximum.
- Derivation sketch: Pdc = (2/pi) Im Vcc; Pac = Im Vp/2; eta = Pac/Pdc.
- Crossover distortion near zero crossing comes from VBE; class AB bias removes it.
**Past KTU question:** Elaborate on the operation of class B amplifiers and derive their efficiency.

## Class C amplifier
Definition: Conducts for much less than half a cycle (typically 120-150 degrees), with a resonant load restoring the waveform.
- Efficiency approaches 80-90% because the transistor is off most of the time.
- The tuned LC load removes harmonic distortion, making it suitable for RF carriers.
- Conduction angle controls output power and efficiency; distortion is high.
**Past KTU question:** With a neat circuit diagram explain the working and efficiency of the class C amplifier.

## Multivibrators using BJTs
Definition: Two-transistor regenerative circuits whose states switch between stable and quasi-stable.
- Astable: no stable state, oscillates freely; two cross-coupled CE stages with capacitors charging alternately; f is about 1/(1.4 RC) when symmetric.
- Monostable: one stable state and one quasi-stable; a trigger starts it and it returns after T = 0.69 RC.
- Bistable: two stable states (a flip-flop), toggled by triggers.
- Operation relies on loop gain greater than 1 and the capacitor voltage crossing VBE(active).
**Past KTU question:** Elucidate the working of astable multivibrator using BJT.

## The 555 timer
Definition: An 8-pin IC containing two comparators, a flip-flop, a discharge transistor and a resistive divider.
- Pins: 1 GND, 2 TRIG, 3 OUT, 4 RESET, 5 CTRL, 6 THRES, 7 DISCH, 8 VCC.
- The internal divider sets 1/3 VCC at the trigger comparator and 2/3 VCC at the threshold comparator.
- Astable mode: T = 0.693 (R1 + 2R2) C; the duty cycle is set by R1 and R2.
- Monostable mode: pulse width T = 1.1 RC.
**Past KTU question:** Draw the functional diagram of 555 timer IC and explain; describe the operation of a monostable multivibrator using 555 timer IC.

## Quick self-check
1. Why is class C unsuitable for audio?
   Answer: Its short conduction angle and tuned load produce severe distortion unless the load is resonant at one frequency.
2. What determines the frequency of a BJT astable multivibrator?
   Answer: The RC time constants of the cross-coupled capacitors charging through the base resistors.
3. What comparator levels does the 555 use in the standard configuration?
   Answer: 1/3 VCC for trigger and 2/3 VCC for threshold.
