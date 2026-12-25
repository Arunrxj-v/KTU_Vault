# MEASUREMENTS AND INSTRUMENTATION (EET203) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces the measuring system and its performance characteristics, both static and dynamic, together with the types of errors. It then covers the measurement of voltage and current using moving-coil and moving-iron instruments, range extension with shunts and multipliers, DC/AC meters, ohmmeters and multimeters.

## Block schematic of a measuring system
A measuring system converts the quantity under test into a readable output through a chain of functional blocks.
- **Transducer/sensor:** converts the physical quantity into an electrical signal.
- **Signal conditioner:** amplifies, filters, linearises or converts the signal.
- **Display/recorder:** presents the result in a readable form.
- Auxiliary blocks include power supplies and calibration standards.
**Exam tip:** Draw the block diagram with the input quantity on the left and the indication on the right - a common short-answer question.

## Static characteristics
Static characteristics describe performance with slowly varying or constant inputs.
- **Accuracy:** closeness of the indicated value to the true value, expressed as error or % of full scale.
- **Precision:** repeatability of the reading, not necessarily closeness to truth - a meter can be precise but inaccurate.
- **Resolution:** smallest input change that produces a detectable output change.
- **Sensitivity:** output change per unit input change; linearity, threshold, drift and dead zone also describe static behaviour.
**Exam tip:** Accuracy and precision are different concepts - make the distinction explicit in answers.

## Dynamic characteristics
Dynamic characteristics describe the response to a changing input.
- **Repeatability:** agreement of readings for the same input under the same conditions.
- **Reproducibility:** agreement for the same input under changed conditions (observer, time, method).
- **Fidelity:** ability to reproduce the input waveform without distortion.
- **Dynamic response:** speed of response, step response, damping and settling time.
**Exam tip:** Repeatability is short-term and same-condition; reproducibility is long-term and changed-condition.

## Errors in measurement
- **Gross errors:** human mistakes - misreading, wrong connection, wrong recording.
- **Systematic errors:** instrumental (calibration, loading effect), environmental (temperature, humidity) and observational (parallax).
- **Random errors:** unpredictable fluctuations, estimated statistically and reduced by averaging repeated readings.
**Exam tip:** Systematic errors can be corrected by calibration; random errors cannot, but their effect is reduced by repeated measurement.

## Moving-coil and moving-iron instruments
- **Moving coil (PMMC):** a coil in a permanent magnetic field deflects proportionally to current; measures DC only (or rectified AC), has a uniform scale and high sensitivity; the D'Arsonval movement is the classic example.
- **Moving iron:** an iron vane is attracted or repelled by the field of a fixed coil; works on AC and DC, reads RMS values, has a non-uniform scale and lower precision.
**Exam tip:** PMMC reads the average value; on AC it indicates zero unless the current is rectified.

## Range extension, shunts, multipliers and multimeters
- **Shunt (ammeter):** Rs = Rm/(m - 1), where m = I/Im is the multiplying factor.
- **Multiplier (voltmeter):** Rse = Rm(m - 1), where m = V/Vm.
- **DC voltmeter:** PMMC movement in series with a multiplier; **DC current meter:** PMMC with a shunt.
- **AC voltmeter/ammeter:** rectifier, moving-iron or electrodynamometer types.
- **Ohmmeter:** series type (set full-scale deflection with shorted leads) and shunt type.
- **Multimeter:** combined V, I and Ω functions with range switching.
**Exam tip:** The shunt carries most of the current while the meter carries Im - the ratio m drives every range-extension numerical.

## Quick self-check
1. What is the difference between accuracy and precision? - Accuracy is closeness to the true value; precision is repeatability.
2. What is the formula for an ammeter shunt? - Rs = Rm/(m - 1), with m = I/Im.
3. What does a PMMC meter read on pure AC? - Zero, since it responds to the average value unless the current is rectified.
