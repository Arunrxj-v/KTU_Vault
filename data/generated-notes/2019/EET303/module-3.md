# Microprocessors and Microcontrollers (EET303) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the Raspberry Pi experiments: reading temperature and humidity from a DHT11 sensor, reading analog data from an MCP3008 ADC, and controlling a servo motor. It focuses on GPIO programming in Python, sensor protocols, SPI communication and PWM-based actuator control.

## DHT11 temperature and humidity sensing
- The DHT11 is a low-cost digital sensor with a single-wire data protocol; it returns 40 bits: humidity integer/decimal, temperature integer/decimal and a checksum.
- Timing-sensitive bit stream: a short high pulse is 0, a long high pulse is 1; the checksum verifies the frame.
- On Raspberry Pi, use a Python library (e.g., Adafruit_DHT) and a suitable GPIO pin with a pull-up resistor; the supply is 3.3 V or 5 V per module.
Tiny example:
```
import Adafruit_DHT
h, t = Adafruit_DHT.read_retry(Adafruit_DHT.DHT11, 4)
print(t, h)
```
**Exam tip:** Mention the sensor's accuracy (±2 °C, ±5 % RH) and its 1 Hz maximum sampling rate.

## Analog input with MCP3008
- The MCP3008 is a 10-bit, 8-channel ADC communicating over SPI; the Pi has no analog inputs of its own, so the ADC is essential.
- Wiring: VDD to 3.3 V, VREF to 3.3 V, AGND/DGND to ground, CLK/MOSI/MISO/CS to the SPI pins, CH0-CH7 to sensors.
- The Pi's SPI bus must be enabled; Python (spidev or gpiozero) sends a 3-byte command: start bit, single-ended/differential + channel, and a don't-care byte, receiving 10 result bits.
- Resolution: 3.3 V/1024 ≈ 3.2 mV per LSB.
Tiny example: reading an LDR on channel 0 gives a value 0-1023 that maps to light intensity.

## Servo motor control
- A hobby servo expects a 50 Hz PWM signal with a 1-2 ms high pulse (1.5 ms ≈ centre, 1 ms ≈ 0°, 2 ms ≈ 180°).
- On the Pi, gpiozero's Servo class or pigpio generates stable PWM; the duty cycle maps to angle.
- Servos draw significant current - use an external 5 V supply with a common ground rather than powering from the Pi.
- Control loop: read a desired angle, compute the pulse width, apply PWM, and optionally read feedback if the servo has a position output.

## Quick self-check
1. Why does the Raspberry Pi need an MCP3008? - The Pi has no built-in analog inputs, so the ADC converts analog sensor voltages to digital SPI data.
2. What pulse widths command a standard servo? - About 1 ms for 0°, 1.5 ms for centre and 2 ms for 180° at 50 Hz.
3. How is a DHT11 bit encoded? - By the length of the high pulse: short for 0, long for 1.
