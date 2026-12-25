# Microprocessors and Microcontrollers (EC305) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module groups the NodeMCU (ESP8266) experiments: displaying text on an I2C OLED, fading an LED with PWM, and reading an LDR analog value to the serial monitor. It covers I2C, PWM and the ESP8266's single analog input.

## Experiment 10: OLED display over I2C using NodeMCU
**Aim:** display text on a 0.96" OLED using I2C.
```cpp
#include <Wire.h>
#include <Adafruit_SSD1306.h>
Adafruit_SSD1306 display(128, 64, &Wire, -1);
void setup() {
  Wire.begin(4, 5);              // SDA=D2(GPIO4), SCL=D1(GPIO5)
  display.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  display.clearDisplay();
  display.setTextSize(1);
  display.setCursor(0, 0);
  display.println("Hello KTU");
  display.display();
}
```
- **I2C** uses two open-drain lines, SDA (data) and SCL (clock), each with a pull-up; the master addresses slaves - the SSD1306 default address is `0x3C`.
- **Exam tip:** know that I2C needs only two wires for many devices, while SPI needs four plus a chip-select per device.

## Experiment 11: PWM LED fade using NodeMCU
**Aim:** fade an LED in and out using PWM.
```cpp
for (int duty = 0; duty <= 1023; duty += 5) {
  analogWrite(LED, duty); delay(10);
}
```
- `analogWrite(pin, value)` with `value` from 0 to 1023 (10-bit resolution) on the NodeMCU; the default PWM frequency is 1 kHz.
- **Average voltage** = duty × Vcc / 1023; the eye sees the average brightness.
- The LED must be on a PWM-capable GPIO with a series resistor.
- **Exam tip:** explain "PWM controls average power by switching fast" - and mention that the ESP8266 has software PWM on all GPIOs.

## Experiment 12: Read an LDR and print to the serial monitor
**Aim:** read an analog sensor (LDR) on the NodeMCU and show the value on the serial monitor.
```cpp
void setup() { Serial.begin(115200); }
void loop() {
  int v = analogRead(A0);   // 0..1023
  Serial.println(v);
  delay(500);
}
```
- The LDR forms a **voltage divider** with a fixed resistor: `Vout = Vcc × Rfixed/(Rfixed + RLDR)`; light lowers `RLDR`.
- The NodeMCU/ESP8266 has exactly **one** 10-bit ADC input (A0) with a 0-1.0 V input range on some boards (often scaled to 3.3 V by an on-board divider) - check the board.
- `Serial.begin(115200)` must match the monitor's baud rate.
- **Exam tip:** be ready to state why `analogRead` returns 0-1023 - 10-bit ADC.

## Quick self-check
1. Which pins are SDA and SCL on the NodeMCU default I2C? - `D2` (GPIO4, SDA) and `D1` (GPIO5, SCL).
2. What is the PWM resolution of `analogWrite` on the NodeMCU? - 10 bits (0-1023).
3. How many ADC channels does the ESP8266 expose? - One (A0).
