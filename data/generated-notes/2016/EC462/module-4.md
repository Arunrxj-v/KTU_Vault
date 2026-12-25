# Mixed Signal Circuit Design (EC462) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers data converters: the specifications of DACs and ADCs, the main DAC and ADC architectures, and the design trade-offs between speed, resolution, accuracy and power.

## DAC and ADC specifications
- **Resolution:** N bits; the least significant bit is LSB = FSR/2^N.
- **Static errors:** offset, gain error, INL (integral nonlinearity) and DNL (differential nonlinearity); monotonicity is guaranteed when DNL > −1 LSB.
- **Dynamic measures:** SNR = 6.02N + 1.76 dB for an ideal N-bit converter (quantisation noise), plus THD, SFDR and ENOB.
- **Sampling:** the Nyquist criterion requires f_s > 2·f_max; anti-alias filtering precedes the ADC.
- A figure of merit such as FOM = P/(2^N·f_s) compares converters.

## DAC architectures
- **Resistor string:** 2^N equal resistors tapped by switches - inherently monotonic, but large area and switch capacitance limit resolution.
- **R-2R ladder:** binary-weighted currents from a matched resistor network; area-efficient but sensitive to resistor mismatch.
- **Current steering:** binary- or thermometer-weighted current sources summed into a load - fast, used in high-speed DACs; matching and glitches are the main issues.
- **Charge scaling:** a binary capacitor array redistributes charge - the core of SAR ADCs; relies on precise capacitor ratios.
- **Cyclic:** iteratively doubles the residue - small area but sequential operation.
- **Pipeline:** each stage resolves a few bits and passes the amplified residue - high speed with pipeline latency.

## ADC architectures
- **Flash:** 2^N − 1 comparators in parallel - fastest, but area and power grow exponentially with resolution.
- **Successive approximation (SAR):** a binary search using a DAC and comparator over N cycles - good resolution, moderate speed, low power; each decision halves the remaining range.
- **Oversampling (Σ-Δ):** samples far above Nyquist, shapes quantisation noise out of band, then filters and decimates - high resolution for low-bandwidth signals; SNR improves with oversampling ratio and noise-shaping order.

**Exam tip:** Compare flash, SAR and oversampling ADCs on speed, resolution and power with a short table.

## Quick self-check
1. What is the SNR of an ideal 10-bit ADC? - About 62 dB (6.02·10 + 1.76).
2. Which DAC type is inherently monotonic? - The resistor-string DAC.
3. How does a SAR ADC work? - It performs a binary search with a DAC and comparator, one bit per cycle.
