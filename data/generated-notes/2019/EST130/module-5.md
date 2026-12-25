# Basics Of Electrical & Electronics Engineering (EST130) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers basic electronic circuits and instrumentation: rectifiers, power supplies, the common-emitter RC-coupled amplifier with its frequency response, and the block diagram of an electronic instrumentation system.

## Rectifiers and DC Power Supplies
A DC power supply converts AC mains into regulated DC.

- **Block diagram:** transformer (step down) → rectifier → filter → regulator → load.
- **Full-wave bridge rectifier:** four diodes in a bridge. During the positive half cycle, two opposite diodes conduct; during the negative half cycle, the other two conduct. Both half cycles are rectified, so the output ripple frequency is twice the supply frequency.
- Output (no filter): average Vdc = 2Vm/π ≈ 0.637Vm; RMS = Vm/√2; ripple factor ≈ 0.48; efficiency ≈ 81%.
- **Capacitor filter:** charges to the peak and discharges through the load between peaks, reducing ripple; ripple factor ≈ 1/(4√3 f C R_L).
- **Zener voltage regulator:** a reverse-biased Zener holds a nearly constant voltage; a series resistor drops the excess. Vout ≈ Vz.

**Exam tip:** for the bridge, remember two diodes conduct at any time, and the PIV of each diode is Vm (not 2Vm as in a centre-tap rectifier).

## Amplifiers and Public Address System
- **Public address (PA) system block diagram:** microphone → preamplifier → mixer/equaliser → power amplifier → loudspeaker.
- **Common-emitter RC-coupled amplifier:** input signal applied to the base through a coupling capacitor; emitter resistor with bypass capacitor stabilises the operating point; the RC-coupled collector circuit connects to the next stage. It provides voltage and current gain and a 180° phase shift.
- **Frequency response:** gain is roughly constant in the mid-band, falls at low frequencies (coupling and bypass capacitors increase reactance) and at high frequencies (transistor internal capacitances and gain-bandwidth limits). Bandwidth is the range between the half-power (-3 dB) frequencies; the gain-bandwidth product is constant.
- **Voltage divider bias:** R₁ and R₂ fix the base voltage, an emitter resistor provides negative feedback, giving a stable Q-point largely independent of β.

## Electronic Instrumentation System
Block diagram: sensor/transducer → signal conditioning (amplifier, filter) → ADC → processor/display → output, with a power supply. The transducer converts a physical quantity into an electrical signal; signal conditioning makes it suitable for measurement; the display presents the result. Examples include digital multimeters and data-acquisition systems.

**Exam tip:** in "explain with a block diagram" questions, label every block and state its function in one line.

## Quick self-check
1. What is the PIV of each diode in a bridge rectifier? → Vm, the peak value of the input voltage.
2. Why does amplifier gain fall at high frequencies? → Internal junction capacitances reduce the effective gain as frequency rises.
3. Name the blocks of a DC power supply. → Transformer, rectifier, filter, regulator.
