# Mechanical Measurements And Metrology (RAT342) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 2 deals with the measurement of force and power. Force is sensed through elastic deflection, strain or electromagnetic effects; power is measured by absorbing the output of a machine or by transmitting the torque through a rotating element.

## Force measurement

**Past KTU question:** Describe the construction and working of cantilever beams for force measurement.

A cantilever beam is fixed at one end and loaded at the free end. The tip deflection is

δ = FL³/(3EI)

and the surface strain at the root is ε = 6FL/(Ebh²). Bonding strain gauges near the root converts the deflection into an electrical signal. The beam is simple, robust and gives good sensitivity for small forces; the choice of length and section trades sensitivity against stiffness and strength.

**Past KTU question:** Explain the working principle of load cells and discuss different types of load cells used for force measurement.

A load cell is a transducer that converts force into an electrical signal, usually with strain gauges in a Wheatstone bridge. Types:

- Strain-gauge load cell: bonded foil gauges on a column, beam or ring; most common, accurate and wide range.
- Hydraulic load cell: force on a piston pressurises fluid, read by a pressure gauge; robust, slow.
- Pneumatic load cell: force balances against air pressure through a nozzle-flapper; used in process plants.
- Piezoelectric load cell: quartz crystal generates charge under force; excellent for dynamic loads, poor for static.
- Magnetostrictive and capacitive types for special applications.

The bridge output is small, so an instrumentation amplifier and temperature compensation are needed.

**Past KTU question:** How is a fuel cell used for force measurement?

A fuel cell converts chemical energy to electricity, so it is not a conventional force sensor. In measurement laboratories "fuel cell" sometimes refers to a hydraulic load cell in which the pressure of a fluid is used as the force measure; the force is balanced by the pressure produced, and the pressure gauge is calibrated in force units. It is used where a large static force must be measured and electrical equipment is unsafe.

## Power measurement

**Past KTU question:** Compare how power using absorption and transmission is measured by dynamometers.

- Absorption dynamometer: absorbs the whole output power as heat (Prony brake, rope brake, hydraulic dynamometer, eddy-current dynamometer). Power P = ωT, measured from the braking torque and speed. Simple, but the machine's output is wasted.
- Transmission dynamometer: measures the torque transmitted through a shaft while the machine continues to do useful work (torsion bar, strain-gauge shaft, belt transmission type). More complex but suitable for field and efficiency tests.

**Past KTU question:** Explain how power is measured using a dynamometer.

Torque is balanced or measured, then multiplied by angular speed: P = 2πNT/60. In a Prony brake, T = W·L where W is the load on the arm and L the lever arm; in a hydraulic dynamometer, T is proportional to the water flow and the reaction force on the casing.

**Past KTU question:** Describe the construction and operation of a torsion bar dynamometer with a neat sketch.

A torsion bar of known polar second moment J and modulus G is inserted in the drive line. The angle of twist θ over length L is measured by a phase-displacement pickup or optical grating at the two ends. Since θ = TL/(GJ), the torque is T = GJθ/L and the power is P = ωT. Slip rings or non-contact pickups carry the signal from the rotating shaft.

**Exam tip:** For each dynamometer, state what is measured (force and speed, or twist and speed), and whether the power is absorbed or transmitted.

## Quick self-check

1. Cantilever tip deflection formula? Answer: δ = FL³/(3EI).
2. Why is a piezoelectric load cell good for dynamic force? Answer: it produces a charge proportional to force with high stiffness and fast response, but the charge leaks away for static loads.
3. How is power found from torque? Answer: P = 2πNT/60.
