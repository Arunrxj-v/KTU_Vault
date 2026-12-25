# Special Electrical Machines And Application (MRT434) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module surveys further special machines: switched reluctance motors, synchronous reluctance motors, linear motors, universal motors, hysteresis motors, and permanent-magnet generators. It ends with selection criteria that tie machine types to automation applications.

## Switched reluctance motor (SRM)
The SRM has a salient-pole stator with concentrated windings and a passive salient rotor. Torque arises from the tendency of the rotor to align with the excited phase to maximize inductance.

Key points:
- Simple, robust construction; no magnets or brushes.
- Requires an asymmetric bridge converter and position sensing.
- High torque ripple and acoustic noise are the main drawbacks.
- Fault-tolerant: phases are electrically independent.

**Exam tip:** explain that torque is produced by dL/dtheta - reluctance torque - not by magnet interaction.

## Synchronous reluctance motor (SynRM)
The SynRM uses a rotor with flux barriers to create a large inductance difference L(d) >> L(q). Torque is T = 1.5p(L(d)-L(q))i(d)i(q). It has no magnets, high efficiency and is often combined with small magnets (PM-assisted).

Key points:
- Rotor losses are low; efficiency approaches PM machines.
- It needs a frequency converter with FOC.
- Used in pumps, compressors and general industrial drives.

## Linear motors
A linear motor is an induction or permanent-magnet motor unrolled: the stator becomes a track and the mover translates directly.

Key points:
- No rotary-to-linear conversion, so no ball screw or belt backlash.
- High acceleration, high speed, long travel with multiple stator segments.
- Used in machine tools, semiconductor stages, maglev and material handling.
- Types: linear induction, linear PMSM, linear synchronous, tubular and moving-magnet designs.

## Universal motor
A series-wound commutator motor that runs on AC or DC, with high speed and high power-to-weight ratio. Used in power tools, mixers and vacuum cleaners. Brushes limit life; speed control uses thyristors or TRIACs.

## Hysteresis motor
The torque comes from magnetic hysteresis in a rotor of magnetically hard material. It runs synchronously and very quietly with low starting torque - used in tape recorders and precision instruments.

## Other machines
- **Permanent-magnet generators:** used in wind turbines and small hydro.
- **Reluctance stepper and torque motors:** low-speed high-torque direct drives.
- **Brushless doubly-fed machines:** specialized variable-speed applications.

## Selection criteria for applications
- Load torque-speed profile and duty cycle.
- Required efficiency, power density and overload.
- Precision, stiffness and control bandwidth.
- Environment (temperature, dust, washdown) and maintenance access.
- Cost, converter compatibility and availability.

Key points:
- Servo PMSM for high-precision motion; steppers for simple open-loop indexing; SRM/SynRM for robust, magnet-free industrial drives; linear motors for very high speed and precision.
- The drive and the machine must be matched.

**Exam tip:** build a comparison table of machine types versus typical application.

## Quick self-check
1. Why is the SRM robust? Answer: it has a passive rotor with no magnets or brushes and independent phases.
2. What creates torque in the SynRM? Answer: the rotor saliency inductance difference L(d)-L(q).
3. Name one advantage of linear motors. Answer: direct linear motion without backlash mechanisms.
