# Microprocessors and Microcontrollers (EC305) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module collects the Arduino experiments: LED blinking, ultrasonic distance measurement, interfacing a 16×2 LCD, and a simple web server that controls an LED. It covers digital output, sensor timing, parallel display interfacing and basic networking.

## Experiment 4: LED blinking using Arduino
**Aim:** blink an LED connected to a digital pin.
```cpp
void setup() { pinMode(13, OUTPUT); }
void loop() {
  digitalWrite(13, HIGH); delay(500);
  digitalWrite(13, LOW);  delay(500);
}
```
- `setup()` runs once; `loop()` repeats forever.
- An LED needs a series resistor (about 220-330 Ω) to limit current.
- **Exam tip:** explain `pinMode` roles - OUTPUT drives the pin, INPUT reads it, `INPUT_PULLUP` enables the internal resistor.

## Experiment 5: Ultrasonic distance measurement
**Aim:** measure distance with an HC-SR04 sensor.
- Trigger pin: a 10 µs HIGH pulse; the sensor then sends an 8-cycle 40 kHz burst.
- Echo pin stays HIGH for the round-trip time; distance `= (echo_time × 340 m/s) / 2`, often `pulseIn(echo, HIGH) * 0.034 / 2` cm.
- Wire VCC to 5 V, Trig and Echo to digital pins, GND common.
- **Exam tip:** division by 2 is because the pulse travels to the object *and back* - a common viva question.

## Experiment 6: Interfacing a 16×2 LCD and displaying text
**Aim:** display text on a 16×2 alphanumeric LCD using the Arduino.
```cpp
LiquidCrystal lcd(RS, EN, D4, D5, D6, D7);
lcd.begin(16, 2);
lcd.setCursor(0, 0);
lcd.print("Hello KTU");
```
- Data pins D4-D7 are used in **4-bit mode**; RS selects instruction/data, EN latches.
- Contrast is set with a potentiometer on V0.
- `lcd.setCursor(col,row)` positions the cursor; `lcd.clear()` clears the display.
- **Exam tip:** know the pin functions RS, RW and EN - RS = 0 instruction, RS = 1 data.

## Experiment 15: Simple web server controlling an LED
**Aim:** run a web server on the Arduino (Ethernet/Wi-Fi shield or ESP-based board) that turns an LED on/off from a browser.
- Create a `WebServer server(80)`; register handlers for `/` and `/led?state=on`.
- The browser sends an HTTP GET; the server parses the request and calls `digitalWrite`.
- Respond with an HTTP status line and a small HTML page.
- **Exam tip:** mention the request/response cycle - HTTP GET from the client, 200 OK response from the board.

## Quick self-check
1. Why does the ultrasonic distance formula divide by 2? - The echo time is for the out-and-back path.
2. What do RS, RW and EN do on a 16×2 LCD? - RS selects data/instruction, RW selects read/write, EN latches the data.
3. What is the role of `setup()` in an Arduino sketch? - It runs once at start-up for initialization.
