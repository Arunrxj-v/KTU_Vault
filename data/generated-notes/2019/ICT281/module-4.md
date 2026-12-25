# Introduction To Sensors And Transducers (ICT281) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module covers what happens after the sensing element: signal conditioning, conversion to digital data, smart-sensor architectures and practical selection for embedded and IoT systems. It closes the loop between the analogue world of Module 1-3 and a digital processor.

## Signal conditioning circuits

Signal conditioning amplifies, filters, linearizes and converts the sensor output into a form an ADC can accept.

- **Wheatstone bridge:** V_o = V_s[(R_2/(R_1+R_2)) - (R_4/(R_3+R_4))]; used for resistive sensors.
- **Instrumentation amplifier:** high input impedance, high CMRR, set gain G = 1 + 2R/R_gain; ideal for bridge outputs.
- **Charge amplifier:** converts piezoelectric charge to voltage.
- **Filters:** low-pass removes noise, high-pass removes drift; anti-aliasing filter before sampling is essential.
- **Isolation and excitation:** protect the processor and supply the sensor.

**Exam tip:** Explain why an instrumentation amplifier is preferred over a single op-amp for bridge signals (input impedance + common-mode rejection).

## Data conversion and digital interfacing

- **ADC basics:** resolution (bits), quantization error = ±1/2 LSB, sampling rate and Nyquist criterion (f_s > 2f_max).
- **Sample-and-hold** keeps the input steady during conversion.
- Common ADC types: successive approximation (fast, general), sigma-delta (high resolution, slow), flash (fastest, low resolution).
- Digital sensor interfaces: **I2C** (two-wire, addressed), **SPI** (four-wire, fast), **UART** (point-to-point), and industrial buses such as **CAN**, **RS-485** and **Modbus**.
- Signal integrity: shielding, twisted pairs, proper grounding and decoupling reduce noise.

**Exam tip:** Compute quantization step as V_ref/2^n and explain the trade-off between resolution and speed.

## Smart sensors and MEMS

A **smart sensor** integrates sensing, signal conditioning, processing, memory and communication in one package.

Key points:
- On-chip compensation, self-calibration, linearization and diagnostics improve accuracy.
- **MEMS** (micro-electro-mechanical systems) fabricate tiny sensors such as accelerometers, gyroscopes and pressure sensors using silicon micromachining.
- Wireless sensor nodes combine MEMS sensors, a microcontroller and a radio (Wi-Fi, BLE, Zigbee, LoRa) - the building block of IoT.

**Exam tip:** Draw the smart-sensor block diagram: sensing element -> conditioning -> ADC -> microcontroller -> communication.

## Selecting a sensor

Selection balances technical and practical criteria:
- Range, sensitivity, accuracy, resolution and dynamic response.
- Environment: temperature, humidity, vibration, EMI, corrosive media.
- Cost, power consumption, size, reliability, calibration interval and availability.
- Output interface compatibility with the rest of the system.

**Exam tip:** For a design question, tabulate two candidate sensors against these criteria before recommending one.

## Quick self-check

1. What is the quantization error of an n-bit ADC? - ±1/2 LSB = ±V_ref/(2·2^n).
2. Why is an anti-aliasing filter needed? - To remove components above the Nyquist frequency before sampling.
3. Name three blocks of a smart sensor. - Sensing element, ADC/microcontroller, communication interface.
