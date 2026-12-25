# Mechanical Measurements And Metrology (RAT342) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 3 covers transducers for displacement, temperature and speed. Each case follows the same pattern: a physical effect converts the quantity into a voltage, resistance or frequency, and the conditioning circuit turns it into a readable output.

## Displacement measurement

**Past KTU question:** Explain the construction and working principle of a resistive potentiometer.

A resistive potentiometer is a wire-wound or conductive-plastic track with a sliding wiper. The output voltage is a fraction of the excitation: Vo = Vi·(x/L) for a linear track. It is simple, passive and gives a large output, but it suffers from sliding wear, limited resolution (one wire turn), finite bandwidth and loading error unless the meter impedance is high. It is used for moderate-accuracy position sensing.

**Past KTU question:** Describe the working principle and construction of an LVDT. How does it measure linear displacement, and what are its advantages?

An LVDT (linear variable differential transformer) has one primary winding and two secondary windings on either side, with a movable soft-iron core. The primary is excited with AC; the secondaries are connected in opposition. With the core centred, the output is zero. Moving the core changes the mutual inductance, so the output amplitude grows with displacement and its phase (0° or 180°) indicates direction. Demodulation converts this to a DC signal.

Advantages: frictionless (no contact), excellent linearity and resolution, infinite life, rugged, and it can measure both sides of zero. Limitations: needs AC excitation and demodulation, is sensitive to stray fields, and has a limited stroke relative to size.

## Temperature measurement

**Past KTU question:** Define Resistance Temperature Detector.

An RTD is a temperature sensor whose resistance rises predictably with temperature. For platinum, the Callendar–Van Dusen equation is approximately R(T) = R0(1 + αT) with α ≈ 0.00385/°C. It is accurate and stable but needs a bridge and self-heating compensation. Thermistors have a larger, non-linear (often negative) coefficient; thermocouples use the Seebeck effect and are cheaper but need cold-junction compensation.

**Past KTU question:** Give any 3 applications of a bimetallic strip.

A bimetallic strip is two bonded metals with different expansion coefficients; heating bends it toward the lower-expansion side.

- Thermostats in ovens, irons and incubators.
- Temperature indicators and over-temperature cut-outs.
- Thermal overload relays in motor starters.
- Clock timing elements and compensation in instruments.

## Speed measurement

**Past KTU question:** Compare mechanical tachometers with electrical and photoelectric tachometers in terms of accuracy and application.

- Mechanical (centrifugal): a rotating mass moves against a spring; simple, no power supply, but low accuracy, wear and limited range; used for local, rough indication on engines.
- Electrical (DC tachogenerator): a small generator whose voltage is proportional to speed; good accuracy and fast response, needs brushes; used in servo feedback.
- Photoelectric: counts pulses from a reflective mark or encoder; very accurate and non-contact, needs a clean optical path; used for laboratory and production measurements.
- Magnetic/inductive and stroboscopic types are alternatives; a stroboscope is accurate for non-contact periodic checks.

**Exam tip:** Compare on accuracy, contact, speed range, cost and typical application in a table-like list.

## Quick self-check

1. What is the output of an LVDT at the null position? Answer: zero, with the core centred.
2. Why is an RTD more stable than a thermistor? Answer: its resistance–temperature relation is more linear and repeatable over a wide range.
3. Give one advantage of a photoelectric tachometer. Answer: non-contact, high accuracy.

Note: the input for this subject mentioned a bevel protractor, slip gauges and a micrometer under Module II; these are covered in Module 4 of these notes.
