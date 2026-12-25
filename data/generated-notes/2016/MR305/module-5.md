# Plc And Data Acquisition Systems (MR305) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers practical converter hardware: interfacing ADCs and DACs with a microprocessor, the weighted-resistor and R-2R ladder DACs, and a worked dual-slope timing calculation.

## Interfacing an ADC with a microprocessor
Using an ADC0808/0809 with an 8-bit bus:
- Data outputs D0-D7 → data bus (or a port).
- Address lines A/B/C select the analog channel.
- ALE latches the channel address; START begins conversion; EOC signals completion; OE enables the output.
- Clock comes from the microprocessor timing or a timer.

```asm
OUT ADC_PORT, 0x01   ; select channel 1 (with START)
WAIT: IN AL, STATUS_PORT
      TEST AL, EOC
      JZ WAIT
IN AL, ADC_PORT     ; read result
```
The ADC must be given a stable reference and the input must stay constant during conversion (sample-and-hold).

**Past KTU question:** Explain briefly the interfacing between ADC and microprocessor with neat sketch.
**Past KTU question:** Explain the interfacing of ADC and DAC with microprocessor using neat diagrams.

## Interfacing a DAC with a microprocessor
A DAC0832 has an 8-bit data input, CS/WR1/WR2 control and two output currents. Connect D0-D7 to the data bus or a port, decode the chip select, and write the byte:

```asm
MOV AL, 80H
OUT DAC_PORT, AL
```

**Past KTU question:** Explain the interfacing of ADC and DAC with microprocessor using neat diagrams.

## Weighted-resistor DAC
An inverting op-amp sums currents through binary-weighted resistors (R, 2R, 4R, 8R...) from the reference:

V_out = -V_ref x (D/2^n)

where D is the digital code. **Drawback:** for n bits the resistor ratio reaches 2^(n-1) (for 10 bits, 512:1), which is hard to fabricate and match accurately; the LSB resistor is very sensitive to tolerance and the on-resistance of the switches.

**How R-2R avoids it:** the R-2R ladder uses only two resistor values (R and 2R) in a repeating network. Each switch injects a current scaled by the ladder, so the ratio is set by the ladder structure rather than by giant resistor spreads - giving good monotonicity, easy trimming and suitability for monolithic ICs, at the cost of slightly more resistors.

**Past KTU question:** Using a circuit diagram, explain the working of Weighted resistor DAC. What is the drawback of Weighted resistor DAC? How is it avoided in R-2R ladder DAC?

## Dual-slope ADC - worked example
An 18-bit counter clocked at 5 MHz, V_in(max) = +12 V, integrator output(max) = -10 V, R = 100 kΩ. Find C.

The integration time for a full count is
T1 = 2^18 / (5 x 10^6) = 262144 / 5 x 10^6 = 0.05243 s.

The integrator ramp is
ΔV = (V_in / (R C)) T1
10 = (12 / (100 x 10^3 x C)) x 0.05243
C = (12 x 0.05243) / (100 x 10^3 x 10) = 6.29 x 10^-7 F ≈ **0.63 uF**.

**Past KTU question:** A dual slope ADC uses an 18-bit counter with a 5 MHz clock. The maximum input voltage is +12 V and maximum integrated output is -10 V. If R = 100 kΩ, find the value of capacitor of the integrator.

## Quick self-check
1. **Which ADC signal tells the processor the conversion is finished?** EOC (end of conversion).
2. **Why is the R-2R ladder preferred in IC DACs?** Only two resistor values are needed, so matching is much better.
3. **What determines the dual-slope conversion time?** T1 (2^n clocks) plus T2 (proportional to input). 
