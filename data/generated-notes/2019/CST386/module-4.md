# Wireless Networks And Iot Applications (CST386) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module turns IoT ideas into working prototypes: embedded computing basics, the major prototyping boards (Arduino, Galileo, Edison, Raspberry Pi, BeagleBone, mBed), and Arduino programming applied to small projects - blinking an LED, ultrasonic distance measurement, room temperature and soil-moisture sensing.

## Embedded Computing Basics
An embedded system is a dedicated computer inside a larger device with a specific function, often with real-time and power constraints.
Core components:
- **CPU/MCU:** execution core; microcontrollers integrate CPU, memory and peripherals on one chip.
- **Memory:** flash/program ROM, RAM for data, EEPROM for persistent settings.
- **I/O:** digital GPIO, analog input (ADC), PWM outputs, and serial interfaces (UART, I2C, SPI).
- **Timers/counters and interrupts:** for periodic tasks and responsive events.
- **Power supply and clock:** battery management, regulators, crystal/oscillator.
- **Peripherals:** comparators, watchdog, DMA, radio.
Firmware is usually written in C/C++ (with MicroPython becoming common). Constraints: kilobytes of RAM, no operating system or a real-time one (FreeRTOS), and deterministic timing.

## Embedded Hardware Unit
A prototyping hardware unit = MCU board + breadboard + jumper wires + sensors/actuators + power source. Inputs connect to GPIO/ADC pins and outputs to pins through drivers. Pull-up/pull-down resistors define a known state; the voltage and current limits of pins must never be exceeded (a relay or transistor is used for loads).

## Embedded Platforms for Prototyping
- **Arduino (Uno/Nano):** ATmega328P, 5 V, easy IDE, huge ecosystem; ideal for quick physical-computing prototypes.
- **Intel Galileo:** Arduino-compatible x86 Quark SoC running Linux; powerful but complex and now discontinued.
- **Intel Edison:** tiny x86 Quark dual-core module with Wi-Fi/BLE; discontinued but historically used for wearables.
- **Raspberry Pi:** full Linux computer (ARM SoC, HDMI, USB, Wi-Fi on recent models); best when networking, cameras or heavy processing are needed, but not great for hard real-time.
- **BeagleBone:** Linux ARM board with many GPIO and PRUs for real-time tasks; good for industrial-style prototyping.
- **mBed:** ARM-based online ecosystem (now Mbed OS) with a browser compiler and libraries for many boards.
**Exam tip:** Compare Arduino vs Raspberry Pi (microcontroller vs full computer, real-time vs OS, power, cost, use case) - a classic question.

## Prototyping and Designing Software - Introduction
Prototyping follows: requirements -> choose platform and components -> wire and test hardware -> write firmware -> test -> iterate -> package. Software design should separate sensor reading, decision logic and output control so the behaviour can be tested with simulated values. Libraries encapsulate drivers; version control should include the sketch and wiring notes.

## Programming using Arduino
Structure:
```cpp
const int LED = 13;
void setup() { pinMode(LED, OUTPUT); Serial.begin(9600); }
void loop() { digitalWrite(LED, HIGH); delay(500); digitalWrite(LED, LOW); delay(500); }
```
Key functions: `pinMode(pin, INPUT/OUTPUT/INPUT_PULLUP)`, `digitalRead/Write`, `analogRead(pin)` (10-bit ADC, 0-1023), `analogWrite(pin, value)` (PWM, 0-255), `delay(ms)`, `millis()`, `Serial.print`, `map(value, inMin, inMax, outMin, outMax)`.

## Traffic Control Lights at a Road Junction
A four-way junction with red/yellow/green LEDs. State sequence: North-South green while East-West red (say 6 s), yellow transitions, then swap. Use states and `millis()` timers instead of blocking `delay()` so pedestrian buttons or sensors can be handled concurrently. Keep min green and all-red clearance intervals, mirroring real signal controllers.

## Blink LED
The "hello world" of embedded systems: configure the pin as output and toggle it with delays. Variations: multiple LEDs in a pattern, a non-blocking blink using `millis()`, and breathing brightness with PWM.

## Find the Distance using an Ultrasonic Sensor
HC-SR04: trigger a 10 µs pulse, then measure the echo pulse width. Distance in cm:
`distance = (echo_microseconds * 0.0343) / 2`, since sound travels ~343 m/s and the pulse goes out and back.
Code sketch: `digitalWrite(TRIG, HIGH); delayMicroseconds(10); digitalWrite(TRIG, LOW); duration = pulseIn(ECHO, HIGH);` then apply the formula. Uses: parking sensors, tank level, obstacle avoidance.

## Estimate Room Temperature
With an LM35 analog sensor, `V = analogRead(A0) * 5.0 / 1023`, and `temperature = V * 100` °C because the LM35 outputs 10 mV/°C. With a thermistor, use the voltage divider and the Steinhart-Hart or Beta equation. Display on the serial monitor or an LCD; add averaging to reduce noise.

## Measuring Soil Moisture Level
A resistive probe forms a voltage divider with the soil: wet soil conducts better, so the analog reading changes. Calibrate two points - dry air and a cup of water - and map the reading to 0-100%:
`percent = map(raw, dryValue, wetValue, 0, 100)` (clamp the result).
Better practice: capacitive sensors (less corrosion), water the plant only below a threshold with hysteresis, and protect the probe from electrolysis by powering it only when measuring.

## Quick self-check
1. *Why is `millis()` preferred over `delay()` in multi-task sketches?* - `delay()` blocks the CPU, while `millis()` lets the loop keep handling other tasks.
2. *How is distance computed from an HC-SR04 echo?* - `distance = (echo time × speed of sound) / 2`.
3. *What does `analogRead()` return on an Arduino Uno?* - A 10-bit value from 0 to 1023 proportional to the input voltage.
