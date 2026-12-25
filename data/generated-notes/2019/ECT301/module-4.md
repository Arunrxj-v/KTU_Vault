# Linear Integrated Circuits (ECT301) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the classic linear-IC building blocks used in timing, frequency synthesis and data conversion: the 555 timer, the 565 phase-locked loop, the 566 VCO, and DAC/ADC circuits including R-2R ladders and successive approximation.

## Timer IC 555 - Functional Diagram
- The 555 contains two comparators (threshold at `2/3 V_CC`, trigger at `1/3 V_CC`), an SR flip-flop, a discharge transistor, and a resistor divider of 5 kΩ each (hence the name).
- Output goes high when the trigger falls below `1/3 V_CC`; it goes low when the threshold rises above `2/3 V_CC`, which also turns on the discharge transistor.
- A reset pin overrides the flip-flop; the control-voltage pin can shift the thresholds.
- It operates from about 4.5 V to 16 V and can sink or source up to roughly 200 mA.

**Exam tip:** Draw the internal block diagram and mark the two comparator levels - most 555 questions start there.

## PLL IC 565
- Building blocks: phase detector, low-pass loop filter, error amplifier, and voltage-controlled oscillator.
- The phase detector compares the input frequency with the VCO output and produces an error voltage; the filter smooths it; the VCO frequency shifts until the loop locks.
- Lock range is the band in which it stays locked; capture range is the narrower band in which it can acquire lock.
- `f_o ≈ 0.25/(R_1 C_1)` for the 565; the free-running frequency is set by `R_1` and `C_1`.
- Applications: FM demodulation, frequency synthesis, clock recovery, tone detection.

## Data Converters - R-2R and Successive Approximation
- **R-2R ladder DAC:** only two resistor values; each bit contributes a binary-weighted current into the summing node. `V_o = -V_ref (D/2^n)`, where `D` is the digital word.
- It is much easier to fabricate accurately than a weighted-resistor DAC because resistor matching is simpler.
- **Successive-approximation ADC:** a comparator, a DAC, and control logic test bits from MSB to LSB, requiring n comparisons for n bits.
- Conversion time is `n` clock periods - fast for its accuracy and widely used in microcontrollers.

## VCO IC 566
- The 566 is a voltage-controlled oscillator: an input voltage sets the charging current of a capacitor, and a Schmitt trigger discharges it, producing a square and triangular output.
- Free-running frequency `f ≈ 2(V_CC - V_in)/(R C V_CC)` (up to a scale factor), so frequency falls as the control voltage rises in the standard configuration.
- Used in function generators, PLLs and sweep circuits; the 565/566 pair forms a simple FM system.

## Astable and Monostable 555 Operations
- **Astable:** `T_high = 0.693(R_A+R_B)C`, `T_low = 0.693 R_B C`, `f = 1.44/((R_A+2R_B)C)`, duty cycle `= (R_A+R_B)/(R_A+2R_B)`.
- **Monostable:** pulse width `T = 1.1 RC`, triggered by a falling edge at the trigger pin; output then stays low until the next trigger.
- Duty cycle above 50% can be obtained in the astable mode by diode-steering the charge path or using a separate discharge resistor.
- The 555 is a workhorse for blinkers, PWM, timers and debouncing.

## DAC and ADC Specifications
- **Resolution:** number of bits or LSB size `= V_FS/2^n`.
- **Accuracy:** absolute error, gain error, offset error and nonlinearity (INL/DNL).
- **Settling time:** time for the DAC output to reach its final value within a specified band.
- **ADC figures:** quantization error (±1/2 LSB), conversion time, sampling rate, signal-to-noise ratio `≈ 6.02n + 1.76 dB`, and aperture error.
- Monotonicity of a DAC is essential for closed-loop control; missing codes matter in ADCs.

## PLL Building Blocks and Applications
- Phase detector (analog multiplier or XOR), loop filter (usually a lag-lead network), VCO, and sometimes a programmable divider.
- With a divider `÷N`, the output frequency is `N` times the reference - the basis of frequency synthesizers.
- Applications: FM demodulators, clock generators, FSK modems, motor speed control, and grid synchronization.

## Quick self-check
1. What are the 555 comparator threshold levels? - `1/3 V_CC` and `2/3 V_CC`.
2. How many comparisons does an 8-bit successive-approximation ADC need? - Eight, one per bit.
3. What is the difference between lock range and capture range? - Lock range is where the PLL stays locked; capture range is the narrower band where it can acquire lock.
