# Linear Integrated Circuits And Digital Electronics(Mc) (EC212) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the interfaces between the analog and digital worlds - DACs and ADCs - together with the memory technologies that store the results. It compares converter architectures by speed, resolution and cost, and works through resolution calculations. It closes the digital half of the subject.

## Digital-to-analog converters
Definition: A circuit that converts a digital code into a proportional analog voltage or current.
- Weighted-resistor DAC: simple, but needs a wide range of accurately matched resistors.
- R-2R ladder: only two resistor values, easily matched on an IC; Vout = -Vref (D/2^n) for an n-bit code.
- Resolution equals Vref/2^n, the LSB size; an 8-bit DAC with 10 mV/bit has a full scale of about 2.55 V.
- Specifications: resolution, linearity (INL/DNL), settling time and monotonicity.
- Example: 8-bit DAC, 10 mV/bit, input 10001010 -> 138 x 10 mV = 1.38 V.
**Past KTU question:** Illustrate the working principle of an R-2R ladder type D/A converter; an 8 bit D to A converter has a resolution of 10 mV per bit - find the analog output for the inputs 10001010 and 00010000.

## Analog-to-digital converters
Definition: A circuit that converts an analog voltage into a digital code.
- Flash ADC: 2^n - 1 comparators in parallel; fastest, but area and power explode with resolution, so it is used alone for 2-4 bits.
- Successive approximation (SAR): a binary search using a DAC and comparator over n clock cycles; a good balance of speed and resolution.
- Dual-slope integrating: accurate and noise-rejecting but slow; used in multimeters.
- Sigma-delta: oversampling and noise shaping; excellent for audio.
- Quantisation error is at most +/- 1/2 LSB.
**Past KTU question:** Discuss briefly about successive approximation type A/D converter; analyse a 2-bit flash ADC with its circuit diagram.

## Specifications and errors
Definition: Parameters describing converter quality.
- Resolution: number of bits or LSB size. Accuracy: closeness to the ideal transfer curve.
- Aperture error is the sampling uncertainty of an ADC; aliasing requires an anti-alias low-pass filter.
- Monotonicity, missing codes and glitch energy matter in DACs.
- The SNR of an ideal n-bit ADC is approximately 6.02n + 1.76 dB.

## Memory overview
Definition: Semiconductor storage classes used alongside converters.
- Volatile: SRAM (cache) and DRAM (main memory). Non-volatile: ROM, PROM, EPROM, EEPROM and flash.
- Data converters are often interfaced through FIFOs and buffers built from SRAM.
**Past KTU question:** Compare the characteristics of EPROM and EEPROM.

## Quick self-check
1. What is the resolution of a 10-bit DAC with a 5 V reference?
   Answer: 5 V/1024, about 4.88 mV.
2. Why is the flash ADC fastest but impractical at high resolution?
   Answer: It needs 2^n - 1 comparators, so area and power grow exponentially.
3. What is the theoretical SNR of an ideal 12-bit ADC?
   Answer: 6.02 x 12 + 1.76, about 74 dB.
