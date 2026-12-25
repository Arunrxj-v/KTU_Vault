# SENSORS AND TRANSDUCERS (RAT312) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module is about how well a sensor performs and how its weak output is made usable. It covers static and dynamic characteristics, calibration and error sources, the distinction between accuracy, precision and resolution, and the signal-conditioning chain that prepares a sensor signal for display, control or digital processing.

## Static characteristics
Static characteristics describe the sensor in steady state:
- **Linearity:** closeness of the output-input curve to a straight line, usually expressed as a percentage of full-scale deviation.
- **Sensitivity:** change in output per unit change in input (dy/dx), with units such as mV/mm.
- **Offset (zero error):** output present when the input is zero.
- **Drift:** slow change of output with time at constant input, usually caused by temperature or ageing.
- **Range and span:** the limits of measurement and their difference.
- **Hysteresis and dead band:** difference between up-scale and down-scale readings, and the input range with no output change.

## Dynamic characteristics
Dynamic characteristics describe the response to a changing input:
- **Response time:** time to reach a specified fraction (often 63.2% or 90%) of the final value.
- **Bandwidth:** the frequency range over which the response remains within a specified ratio (e.g. -3 dB).
- **Transient response:** the time history after a step input - rise time, overshoot, settling time, described by first-order (time constant τ) or second-order (ωn, ζ) models.

A first-order sensor follows y(t) = K·x(t) with lag τ; a second-order sensor may ring if ζ < 1.

## Calibration and error analysis
**Calibration** compares the sensor against a traceable standard and establishes the input-output relation, often as a correction curve or polynomial. **Methods:** manual (dead-weight tester, ice bath) and automated (computer-controlled calibrators, auto-zeroing). Calibration is important because sensor properties drift with time and environment.

**Sources of error:** drift, electrical noise (thermal, shot, 1/f), non-linearity, loading effects, hysteresis, and imperfect reference standards. Errors may be systematic (correctable by calibration) or random (reduced by averaging and filtering).

## Accuracy, precision and resolution
- **Accuracy** is agreement between the measured and true value (closeness to truth).
- **Precision** is repeatability - the spread of repeated measurements under identical conditions.
- **Resolution** is the smallest input change that produces a detectable output change.

A measurement can be precise but inaccurate (consistent bias) or accurate but imprecise (random scatter). Error analysis quantifies how these deviations propagate through the system: for y = f(x1, x2), the uncertainty is Δy = √Σ(∂f/∂xi·Δxi)² for independent random errors. This determines whether the sensor is fit for the application.

## Signal conditioning and processing
**Signal conditioning** converts the raw sensor output into a standard, usable form. Typical functions: amplification, filtering, bridge completion, linearisation, isolation, impedance matching, and conversion to current or digital form.

**Types of signal-conditioning circuits:**
- Instrumentation amplifier (high CMRR, high input impedance)
- Wheatstone bridge (resistive sensors)
- Charge amplifier (piezoelectric sensors)
- Filters (low-pass, high-pass, notch, anti-aliasing)
- Voltage-to-current converters (4-20 mA loops)
- Analog-to-digital converters (SAR, sigma-delta)

**Digital signal processing (DSP)** operates on sampled data: sampling and quantisation, digital filtering (FIR/IIR), FFT for spectral analysis, averaging, calibration correction and feature extraction. DSP gives drift-free, programmable processing, at the cost of needing an ADC, anti-alias filtering and computation.

**Exam tip:** Questions asking "types of signal-conditioning circuits" expect a list with one line of purpose each - bridge, amplifier, filter, isolation, ADC - not just "amplifier".

## Quick self-check
1. **Distinguish accuracy and precision.** Accuracy is closeness to the true value; precision is repeatability of repeated readings. A biased instrument can be precise but inaccurate.
2. **What is bandwidth?** The frequency range over which the sensor response stays within a specified fraction (e.g. -3 dB) of its low-frequency value.
3. **Why is a Wheatstone bridge used with resistive sensors?** It converts a small resistance change into a voltage output and rejects common-mode effects such as temperature drift when properly arranged.
