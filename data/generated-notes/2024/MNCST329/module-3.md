# Sensors and Devices (MNCST329) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys the practical sensor family used in embedded and IoT designs - light, temperature, voltage, humidity, motion, level, USB, Bluetooth, embedded and ultrasonic distance sensors - together with the ADC/DAC conversions that connect them to digital systems. The emphasis is on working principles, typical interfaces and applications of each device.

## Light sensors
Light sensors convert illuminance into an electrical signal. Common types are the LDR, photodiode, phototransistor and digital lux sensors.

- **LDR:** resistance falls as light intensity rises; cheap but slow and imprecise.
- **Photodiode:** a reverse-biased junction delivers a photocurrent proportional to light; fast, used in optical communication.
- **Applications:** automatic street lighting, display brightness control, burglar alarms and solar trackers.

**Exam tip:** "How are light sensors used in IoT systems?" - link them to day/night switching, energy optimisation and ambient-aware displays.

## Temperature sensor with thermistor
A thermistor is a semiconductor resistor with a strong temperature dependence. NTC types fall in resistance as temperature rises; PTC types rise. The relation is approximately R(T) = R0·exp[B(1/T - 1/T0)], with B the material constant in kelvin.

In a common circuit the thermistor forms one arm of a voltage divider, Vout = Vcc·RT/(RT + R), fed to an ADC. Thermistors are cheap, sensitive and small, but nonlinear and limited in range compared with RTDs or thermocouples.

**Exam tip:** be ready to explain both the NTC/PTC distinction and the divider measurement circuit.

## Voltage sensors
Voltage sensors measure potential difference, typically through a resistive divider for high voltages, an isolation amplifier or a Hall-effect voltage sensor. Key characteristics: high input impedance, wide range, galvanic isolation in industrial versions and good linearity. Applications include battery monitoring, power-line sensing and EV battery management.

## ADC and DAC
The ADC converts analog signals into digital codes; the DAC does the reverse for outputs such as audio or analog control.

- **ADC steps:** sampling → quantization → encoding.
- **Resolution:** N bits give 2^N levels; VLSB = Vref/2^N.
- **Common ADC types:** successive approximation (fast, general purpose), flash (fastest, expensive), sigma-delta (high resolution, slow).
- **DAC:** weighted-resistor or R-2R ladder converts a binary word into an analog voltage.

**Exam tip:** numeric problems on ADC resolution and the output voltage of an R-2R DAC are easy marks; practise both.

## DHT11 temperature and humidity sensor
The DHT11 combines a resistive humidity element and an NTC thermistor with an internal 8-bit controller. It outputs a 40-bit serial packet (8-bit humidity integer, 8-bit humidity decimal, 8-bit temperature integer, 8-bit temperature decimal, 8-bit checksum) over a single-wire protocol. It covers roughly 20-90% RH and 0-50 °C with modest accuracy, suiting weather stations and home automation rather than precision work.

## Motion detection and Bluetooth sensors
Motion sensors detect movement - passive infrared (PIR) senses changes in body heat, while microwave or ultrasonic types use Doppler reflections. Bluetooth sensors (BLE beacons, temperature tags) transmit data over short-range low-energy radio to phones or gateways.

## Level, USB and embedded sensors
- **Level sensors:** float switches, ultrasonic and radar types measure liquid or solid levels in tanks.
- **USB sensors:** devices with a USB interface (temperature loggers) plug into a host and appear as a device.
- **Embedded sensors:** integrated inside a chip or product (accelerometers in phones, IMUs in drones).

## Distance measurement with ultrasonic sensor
The HC-SR04 works on sonar: a trigger pulse sends a 40 kHz burst, and the echo pin stays high for the round-trip time. Distance d = v·t/2, where v ≈ 343 m/s in air. Range is typically 2 cm-4 m, limited by beam angle and surface reflectivity.

**Exam tip:** "With a neat sketch explain the ultrasonic proximity sensor" is a 9-mark staple - draw trigger/echo timing and derive d = v·t/2.

## Quick self-check
1. What type is the DHT11 humidity element? Resistive, paired with an NTC thermistor and an 8-bit controller.
2. Compute the LSB for a 12-bit ADC with a 3.3 V reference. 3.3/4096 ≈ 0.806 mV.
3. Give the ultrasonic distance formula. d = v·t/2 with v ≈ 343 m/s.
