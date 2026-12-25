# Sensors and Devices (MNCST329) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the foundation for the rest of the course: how a physical quantity is converted into an electrical signal by a transducer, how that analog signal is conditioned and digitised, and where such sensing electronics sit inside an embedded system. The syllabus covers transducer principles and characteristics, the signal-processing chain (sampling, quantization, amplification, ADC), and the features and application domains of embedded systems.

## Transducers: principles and characteristics
A transducer converts energy from one form to another; a sensor is a transducer that responds to a measurand (temperature, pressure, light) and delivers a usable electrical output.

- **Active vs passive:** active transducers (thermocouple, piezoelectric) generate an electrical output directly; passive ones (thermistor, strain gauge, LVDT) need excitation and change an electrical parameter.
- **Static characteristics:** sensitivity, linearity, accuracy, precision, resolution, hysteresis, dead band, drift and offset.
- **Dynamic characteristics:** response time, time constant, bandwidth and damping determine how fast the sensor follows a changing input.
- **Selection factors:** range, environment, cost, reliability and the required signal interface.

**Exam tip:** definitions of sensitivity, resolution and hysteresis, plus the difference between accuracy and precision, are very common 3-mark questions.

## Signal processing: from analog to digital
Sensor outputs are analog; most embedded systems need digital values, so the signal is amplified and then digitised.

1. **Amplification:** an op-amp or instrumentation amplifier scales a small sensor voltage up to the ADC input range and improves impedance matching.
2. **Sampling:** the continuous signal is captured at discrete instants at frequency fs. The **sampling theorem** requires fs > 2·fmax (the Nyquist rate) to allow reconstruction without aliasing.
3. **Quantization:** each sample is rounded to the nearest of 2^N levels for an N-bit ADC. The step is q = VFS/2^N and the maximum error is ±q/2.
4. **Encoding:** the quantized level is output as a binary code.

For example, a 0-5 V signal digitised by a 10-bit ADC gives q = 5/1024 ≈ 4.88 mV, so the quantization error is about ±2.44 mV.

**Exam tip:** be able to state the sampling theorem and compute resolution/quantization step for a given ADC bit size.

## Embedded systems: features and application domains
An embedded system is a dedicated computer built into a product to perform a specific function, typically with a microcontroller and software stored in ROM/flash.

- **Features:** single purpose, real-time operation, resource constraints (memory, power, cost), tight coupling with sensors and actuators, and high reliability.
- **Application domains:** consumer electronics, automotive control, medical devices, industrial automation, communication devices and IoT sensing nodes.
- **Characteristics:** hardware-software co-design, often reactive and safety-critical, and increasingly networked.

**Exam tip:** "What is an embedded system? Give an example." Answer concisely: a dedicated-purpose computer, e.g. a microwave controller or engine control unit.

## Quick self-check
1. What is the Nyquist rate? Twice the highest signal frequency (fs ≥ 2·fmax) needed to sample without aliasing.
2. Differentiate accuracy and precision. Accuracy is closeness to the true value; precision is closeness of repeated readings to each other.
3. Name two active and two passive transducers. Active: thermocouple, piezoelectric; passive: thermistor, LVDT.
