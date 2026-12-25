# Microprocessors and Microcontrollers (EET303) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the NodeMCU (ESP8266) experiments: displaying text on an OLED through I2C, fading an LED with PWM, and reading an analog LDR value over the serial monitor. It illustrates the ESP8266's Wi-Fi-capable microcontroller platform, serial peripherals and analog capability.

## OLED display over I2C
- A 128x64 SSD1306 OLED uses the I2C bus: SDA (data) and SCL (clock), with 4.7 kΩ pull-ups and an address of 0x3C or 0x3D.
- The display library (Adafruit_SSD1306 with Adafruit_GFX) initialises the panel and draws text at a cursor position.
- I2C is a two-wire synchronous bus with addressing, start/stop conditions and acknowledgements; the NodeMCU default pins are D2 (SDA) and D1 (SCL).
Tiny example:
```
display.begin(SSD1306_SWITCHCAPVCC, 0x3C);
display.clearDisplay();
display.setCursor(0, 0);
display.print("Hello");
display.display();
```
**Exam tip:** Explain why display.display() is needed - drawing happens in a buffer, and display() pushes it to the panel.

## PWM LED fading
- The ESP8266 generates PWM with analogWrite() (or the newer ledc-style APIs), typically 8-10 bit resolution.
- A for-loop ramps the duty cycle from 0 to maximum and back, producing a fade; a small delay sets the visible rate.
- Duty cycle D = t_on/T controls average power: P_avg ≈ D × P_peak.
Tiny example:
```
for (int d = 0; d <= 255; d++) { analogWrite(LED, d); delay(10); }
```
- Connect the LED with a series resistor to a PWM-capable pin.

## Analog sensor reading and serial monitor
- The NodeMCU has a single ADC pin (A0) with a 0-3.3 V range and 10-bit resolution (0-1023); the ESP8266's ADC is often configured to 1.0 V internally, so boards include a divider.
- An LDR in a voltage divider produces a voltage that changes with light: V_out = V_cc·R_fixed/(R_LDR + R_fixed).
- Serial.begin(115200) opens the serial link; Serial.println(value) prints the reading for monitoring or plotting in the IDE.
- Map the raw value to a meaningful unit if needed with map().
**Exam tip:** Remember that A0 is the only analog pin and that the board's input range differs from the ESP8266 chip's internal range.

## Quick self-check
1. Which two pins does I2C use? - SDA (data) and SCL (clock).
2. What does a PWM duty cycle control? - The average power/voltage delivered to the load.
3. How many analog input pins does a NodeMCU expose? - One (A0).
