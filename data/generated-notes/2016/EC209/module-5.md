# Analog Electronics(Mc) (EC209) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers a mixed set of practical devices and systems: the UJT, the phase-locked loop, and the power-supply circuits SMPS and UPS. It emphasises construction, characteristics, block diagrams and applications - the style of question common in KTU papers.

## UJT (Unijunction Transistor)
Definition: A three-terminal device with a single PN junction between an emitter and an n-type silicon bar with two base contacts (B1, B2).
- Structure: n-type bar with a p-type emitter; intrinsic stand-off ratio eta = RB1/(RB1 + RB2), typically 0.5-0.8.
- Peak voltage VP = eta VBB + VD; beyond the peak the device enters negative resistance, useful for relaxation oscillators.
- The peak point, valley point and cutoff define the IE-VE characteristic.
- Applications: sawtooth/relaxation oscillators, thyristor triggering, timing.
**Past KTU question:** Illustrate the construction and characteristics of UJT; discuss the operation and characteristics of UJT.

## Phase-locked loop (PLL)
Definition: A feedback loop that locks an oscillator's phase to a reference signal.
- Blocks: phase detector, low-pass loop filter, voltage-controlled oscillator, and optionally a divider.
- Capture range and lock range describe when the loop can acquire and hold; the loop filter sets dynamics and noise rejection.
- Frequency multiplication: put a divide-by-N in the feedback path so the VCO runs at N times the reference.
- Applications: FM demodulation, clock recovery, frequency synthesis, motor speed control.
**Past KTU question:** Explain the various building blocks of PLL; how can frequency multiplication be achieved using a PLL?

## SMPS (Switched Mode Power Supply)
Definition: A supply that regulates by switching a transistor at high frequency and storing energy in inductors and capacitors.
- Blocks: input rectifier/filter, high-frequency switch, isolation transformer, output rectifier, LC filter and PWM feedback controller.
- Topologies: buck, boost, buck-boost; flyback is common for low-power isolated supplies.
- Advantages: efficiency of 70-95%, small transformer and filter, wide input range.
- Drawbacks: EMI, switching noise and design complexity; layout matters.
**Past KTU question:** Explain about SMPS with a neat block diagram.

## UPS (Uninterruptible Power Supply)
Definition: A backup system that keeps supplying the load when mains power fails.
- Offline (standby): the load runs from mains; the inverter switches in on failure, with a short transfer time.
- Online (double conversion): AC-DC-AC continuously, so the load is isolated from mains disturbances with zero transfer time.
- Line-interactive adds a buck/boost AVR stage between the two.
- Components: rectifier/charger, battery bank, inverter and static transfer switch.
- Key specifications: VA rating, backup time, transfer time and efficiency.
**Past KTU question:** Give a brief description about UPS; differentiate between offline and online UPS; write a short note on online UPS.

## Quick self-check
1. What is the intrinsic stand-off ratio of a UJT?
   Answer: eta = RB1/(RB1 + RB2), the fraction of VBB appearing across the base-1 region.
2. How does a PLL multiply frequency?
   Answer: A divide-by-N in the feedback path makes the VCO lock to N times the reference.
3. Which UPS type gives zero transfer time?
   Answer: The online (double-conversion) UPS, because the load is always fed by the inverter.
