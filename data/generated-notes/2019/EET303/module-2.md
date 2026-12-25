# Microprocessors and Microcontrollers (EET303) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the Arduino-based experiments in the laboratory syllabus: LED blinking, ultrasonic distance measurement, interfacing a 16x2 LCD, and a simple web server that controls an LED. It develops practical skills in digital I/O, timing, sensor interfacing, display drivers and networked embedded control.

## LED blinking using Arduino
- An LED connects to a digital pin through a current-limiting resistor (R = (V_source - V_LED)/I_LED, e.g., (5 - 2)/10 mA = 300 Ω).
- The sketch configures the pin with pinMode(pin, OUTPUT) and toggles it with digitalWrite followed by delay().
- Blink demonstrates GPIO output, the setup()/loop() structure, and timing.
Tiny example:
```
void setup() { pinMode(13, OUTPUT); }
void loop() { digitalWrite(13, HIGH); delay(500); digitalWrite(13, LOW); delay(500); }
```
**Exam tip:** Explain why the resistor is essential (limits current and prevents LED/port damage).

## Ultrasonic distance measurement
- A common module (HC-SR04) has TRIG and ECHO pins; TRIG receives a 10 µs pulse, which launches an ultrasonic burst.
- The ECHO pin stays high for the round-trip time; measure it with pulseIn().
- Distance d = (v_sound × t)/2, with v ≈ 343 m/s at 20 °C, so d(cm) ≈ t(µs)/58.
- Accuracy is limited by temperature, beam width and target reflectivity.

## Interfacing a 16x2 LCD
- The LCD (HD44780-compatible) has data pins D4-D7 (4-bit mode) plus RS, RW and E registers.
- The LiquidCrystal library handles initialisation: lcd.begin(16, 2); print with lcd.print; position with lcd.setCursor(col, row).
- RS selects instruction (0) or data (1); E latches the data on a falling edge; RW selects read/write.
- Contrast is set by the V0 potentiometer; backlight through a resistor.
**Exam tip:** Be ready to explain 4-bit versus 8-bit mode and why 4-bit saves pins.

## Simple web server controlling an LED
- An Ethernet or Wi-Fi shield/module gives the Arduino network access; the server listens on port 80.
- The sketch handles HTTP GET requests: turning the LED on for /H and off for /L, returning a small HTML page.
- IP configuration can be static or DHCP; the serial monitor displays the assigned address.
- Browser requests are parsed as strings; the response includes an HTTP header and body.
This experiment combines networking with GPIO control - the basis of IoT nodes.

## Quick self-check
1. How is distance computed from the ultrasonic echo time? - d = v·t/2, about t(µs)/58 cm.
2. Why is 4-bit LCD mode preferred in many Arduino projects? - It uses four data lines instead of eight, saving pins.
3. What does the web server sketch do with an HTTP request? - Parses the requested path and switches the LED on or off before returning a page.
