# Analog And Digital Electronics (MRT203) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
The operational amplifier is the workhorse of analog electronics: a high-gain differential amplifier used with feedback to build amplifiers, comparators, filters, converters and timers. This module covers the ideal op-amp, its applications, and the 555 timer.

## Ideal operational amplifier
**Past KTU question:** Write the important features of an ideal operational amplifier.

- **Infinite open-loop voltage gain** (A_OL → ∞)
- **Infinite input impedance** (no input current)
- **Zero output impedance** (ideal voltage source output)
- **Infinite bandwidth** and **infinite slew rate**
- **Infinite common-mode rejection ratio (CMRR)**
- **Zero input offset voltage and current**, zero noise, zero drift
- Practical op-amps (e.g. 741) approximate these: gain ~10⁵, input impedance ~2 MΩ, output impedance ~75 Ω.

**Past KTU question:** Why does an OP AMP have high CMRR?

Because it is a differential amplifier: it amplifies the difference (V+ − V−) and rejects signals common to both inputs. The input stage is a matched differential pair with a high-impedance current source tail, so common-mode signals see a large, symmetric impedance and cancel, while differential signals add. CMRR = 20 log₁₀(A_d/A_cm) in dB - important because sensor signals are small and common-mode noise (mains pickup) is large.

**Past KTU question:** List the applications of OP AMP.

- Amplifiers (inverting, non-inverting, instrumentation)
- Comparators and zero-crossing detectors
- Active filters (low-pass, high-pass, band-pass, band-stop)
- Integrator, differentiator
- Sample-and-hold, peak detector
- Voltage-to-current and current-to-voltage converters
- Oscillators, waveform generators, precision rectifiers, PLL filter

## Amplifier configurations
**Past KTU question:** Design a non inverting amplifier with gain.

- Non-inverting: **Av = 1 + Rf/R1**. For a required gain of 11, choose Rf = 100 kΩ and R1 = 10 kΩ (Av = 1 + 10 = 11). The input is applied to V+ and feedback from the output divider to V−.
- Inverting: **Av = −Rf/Rin**, input virtual ground at the V− terminal.

## Comparators
**Past KTU question:** Explain inverting and noninverting comparator using OP AMP.

- A comparator compares V_in with a reference V_ref and saturates to ±V_sat; no feedback (open loop).
- **Inverting comparator:** V_in to V−, reference to V+ - output goes low when V_in exceeds V_ref.
- **Non-inverting comparator:** V_in to V+, reference to V− - output goes high when V_in exceeds V_ref.
- Adding positive feedback gives a **Schmitt trigger** with hysteresis, immune to noise.

## Sample-and-hold and V-I converter
**Past KTU question:** Explain S/H circuit using op-amp.

A sample-and-hold stores an analog value on a capacitor: two op-amp buffers with an analog switch. During "sample", the switch closes and C charges to V_in; during "hold", the switch opens and the buffer holds the stored value. Acquisition time, droop rate and aperture error are key specs; used before ADCs and in peak detectors.

**Past KTU question:** What is a V-I Converter? With appropriate diagrams and mathematical analysis, ... current output. Include at least one real-life application.

A voltage-to-current converter produces an output current proportional to an input voltage. With an op-amp driving a load in the feedback loop, I_out = V_in/R (the feedback resistor senses the current), independent of load resistance. Real-life uses: 4-20 mA industrial current loops, LED drivers, motor drives, and driving coils in instrumentation.

## Differentiator and filters
**Past KTU question:** What are the problems in an ordinary OP AMP differentiator? How can you eliminate this problem in practical differentiator?

- Basic differentiator: input through C to V−, feedback R; V_out = −RC dV_in/dt. Problems: **noise amplification at high frequency**, **instability** (the differentiator behaves like an oscillator at high frequency), and **input impedance decreasing with frequency**.
- Practical fix: add a series resistor R1 at the input (limits high-frequency gain) and a capacitor Cf across Rf (rolls off high frequency) → behaves as a differentiator only over the desired band, with f_a = 1/(2πR1C) and f_b = 1/(2πRfCf).

**Past KTU question:** How does a band stop filter works?

A band-stop (notch) filter attenuates a band of frequencies and passes all others. Implemented by summing a low-pass and a high-pass response (or a Twin-T network); at the notch frequency the two paths cancel. Applications: removing 50 Hz mains hum, eliminating a specific interference tone.

## 555 timer
**Past KTU question:** Using a neat diagram, explain the operation of the 555 Timer in terms of comparators, flip-flop, and discharge transistor.

**Past KTU question:** Describe the working of 555 timer in monostable configuration.

- Internal blocks: two comparators (threshold at 2/3 Vcc, trigger at 1/3 Vcc), an SR flip-flop, a discharge transistor, and an output driver.
- **Astable:** capacitor charges through Ra + Rb to 2/3 Vcc, then discharges through Rb to 1/3 Vcc; **T = 0.693(Ra + 2Rb)C**, duty cycle (Ra+Rb)/(Ra+2Rb).
- **Monostable:** a trigger pulse sets the output high for **T = 1.1 R C**, during which C charges through R to 2/3 Vcc and resets the flip-flop; one output pulse per trigger. Used for debouncing, pulse stretching and timers.

## Quick self-check
1. **Why is the op-amp input current ideally zero?** - Infinite input impedance means no current flows into the inputs.
2. **What are the two equations for inverting and non-inverting gain?** - Inverting: −Rf/Rin; non-inverting: 1 + Rf/R1.
3. **What determines the monostable pulse width of a 555?** - T = 1.1 RC, set by the external resistor and capacitor.
