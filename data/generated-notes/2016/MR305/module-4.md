# Plc And Data Acquisition Systems (MR305) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the analog side of data acquisition: sampling and digitizing, sample-and-hold, the signal flow through a DAQ system, ADC resolution, and the dual-slope, successive-approximation and flash converter types.

## Sampling and digitizing
An analog signal must be sampled at a rate at least twice its highest frequency component (Nyquist criterion) to be reconstructed without aliasing; in practice a low-pass anti-alias filter precedes the sampler. Each sample is then quantized to a finite number of levels by the ADC, producing an n-bit code. Quantization error is at most one half LSB, and the quantization step is q = V_range / 2^n.

**Past KTU question:** Explain Sampling and digitising.

## Sample-and-hold circuit
A sample-and-hold (SHA) tracks the input while the switch is closed (charging a capacitor) and holds the last value when it opens, so the ADC sees a constant input during conversion. Its waveform is a staircase: output follows the input during the track interval, then stays flat during hold. Key parameters are acquisition time, aperture time and droop rate.

**Past KTU question:** Explicate Sample and hold circuit with waveform.
**Past KTU question:** What is a Sample-and-Hold circuit?

## Signal flow in a data acquisition system
Transducer/sensor → signal conditioning (amplify, filter, isolate) → multiplexer → sample-and-hold → ADC → digital processing (PLC/computer) → storage/display; DAC and output conditioning drive actuators when control is needed.

**Past KTU question:** Explain the signal flow in a data acquisition system using its block diagram.

## ADC resolution
Resolution is the smallest input change the converter can distinguish:

**Resolution = V_range / 2^n**

For a 9-bit ADC with input range -5 V to +8 V, V_range = 13 V and 2^9 = 512, so resolution = 13/512 = **25.4 mV/LSB**.

**Past KTU question:** Define Resolution of ADC.
**Past KTU question:** Find the resolution of a 9 bit ADC having input signal range from -5V to +8V.

## Dual-slope ADC
The integrator first integrates the unknown input for a fixed time T1 (counter fills to 2^n). Then it integrates the opposite reference until the output returns to zero, and the counter measures T2. Since the same RC is used:

V_in = V_ref x (T2 / T1) = V_ref x (count / 2^n)

**Advantages:** high accuracy, excellent noise rejection (integrates over many cycles), independent of RC drift. **Disadvantage:** slow (tens of ms). Used in digital multimeters.

**Past KTU question:** Write short note on dual slope ADC.

## Successive-approximation ADC
A SAR register tries each bit from MSB to LSB: it applies a trial code to an internal DAC, compares with the input, keeps the bit if the DAC output is below the input, and clears it otherwise. An n-bit conversion takes n comparisons. Example for a 4-bit ADC, V_ref = 10 V, V_in = 6.2 V: try 1000 (5 V, keep), 1100 (7.5 V, reject), 1010 (6.25 V, reject), 1001 (5.625 V, keep) → code 1001. It trades speed for simple hardware and is the most common general-purpose ADC.

**Past KTU question:** Explain the operation of successive approximation ADC with example.

## Which ADC is fastest?
The **flash (parallel) ADC** is fastest: 2^n - 1 comparators compare the input with reference taps at once, and the encoder outputs the code in a single clock, with no iterative steps. The cost is exponential comparator count, power and die area (8-bit flash = 255 comparators), so flash converters are used for video and high-speed capture and their resolution is limited.

**Past KTU question:** Which is the fastest ADC? Explain with diagram. Why is it fastest?

## Quick self-check
1. **What is the Nyquist rate?** At least twice the maximum signal frequency.
2. **Why is a SHA used before an ADC?** To keep the input constant during conversion.
3. **How many comparisons does an n-bit SAR ADC make?** n.
