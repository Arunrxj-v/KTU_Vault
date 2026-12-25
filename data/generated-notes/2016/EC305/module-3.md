# Microprocessors and Microcontrollers (EC305) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module groups the Raspberry Pi experiments: reading temperature and humidity from a DHT11 sensor, reading analog data through an MCP3008 ADC, and controlling a servo motor. It introduces Python on the Pi, GPIO, SPI and PWM.

## Experiment 7: DHT11 temperature and humidity on Raspberry Pi
**Aim:** read temperature and humidity from a DHT11 sensor and display the values.
- The DHT11 is a **single-wire digital sensor** with a proprietary timing protocol; it needs a pull-up resistor (4.7-10 kΩ) on the data line.
- On the Pi, use a Python library (e.g. `Adafruit_DHT`) with the GPIO number:
```python
import Adafruit_DHT
h, t = Adafruit_DHT.read_retry(Adafruit_DHT.DHT11, 4)
print("Temp:", t, "C  Humidity:", h, "%")
```
- The DHT11 measures 0-50 °C and 20-90% RH with limited accuracy; the DHT22 is more precise.
- **Exam tip:** explain why a pull-up is needed - the open-drain data line must idle HIGH.

## Experiment 8: Analog sensor input using MCP3008 ADC
**Aim:** read analog data from a sensor on the Raspberry Pi, which has no built-in ADC.
- The **MCP3008** is a 10-bit, 8-channel ADC with SPI interface; output code `0-1023` maps to `0-3.3 V`: `V = code × 3.3 / 1023`.
- Wiring: VDD to 3.3 V, VREF to 3.3 V, AGND/DGND to GND, sensor to CH0, and CLK, DOUT, DIN, CS to SPI pins (SCLK, MISO, MOSI, CE0).
```python
from spidev import SpiDev
spi = SpiDev(); spi.open(0, 0)
r = spi.xfer2([1, (8+0) << 4, 0])
value = ((r[1] & 3) << 8) | r[2]
```
- **Exam tip:** the Pi has digital GPIO only - an external ADC is the standard fix, and MCP3008 over SPI is the classic answer.

## Experiment 9: Servo motor control using Raspberry Pi
**Aim:** control the angle of a servo motor from the Pi.
- Servos take a **PWM** pulse repeated every 20 ms; a pulse of about 1 ms gives 0°, 1.5 ms gives 90°, 2 ms gives 180°.
- On the Pi, `RPi.GPIO` / `pigpio` can generate PWM; the 50 Hz frequency is the standard servo frame.
- Duty cycle: `duty = 2.5 + (angle/180) × 10` for many hobby servos (2.5%-12.5%).
- Servo power must come from an external 5 V supply with a common ground - the Pi cannot source the motor current.
- **Exam tip:** distinguish **PWM duty cycle** (average voltage) from the **servo pulse width** interpretation - same signal, different meaning.

## Quick self-check
1. Why does the Raspberry Pi need an MCP3008? - Its GPIO is digital only; MCP3008 adds 10-bit analog input via SPI.
2. What is the SPI pin order from the master to the ADC? - MOSI (data out), MISO (data in), SCLK (clock), CE/CS (chip select).
3. What PWM frequency does a typical hobby servo expect? - 50 Hz, with pulse width between about 1 and 2 ms.
