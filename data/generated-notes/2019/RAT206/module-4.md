# MICROCONTROLLERS AND EMBEDDED SYSTEMS (RAT206) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers a practical board study of Arduino Uno, sample embedded programming, an introduction to the Internet of Things and the role of cloud computing, ending with the communication protocols UART, I2C, SPI and USB.

## Arduino Uno board study
The Arduino Uno is built around the ATmega328P (8-bit AVR) microcontroller with 14 digital I/O pins (6 with PWM), 6 analogue inputs (10-bit ADC), a 16 MHz crystal, 32 KB flash, 2 KB SRAM and 1 KB EEPROM. It includes a USB interface chip, barrel-jack power input, 5 V and 3.3 V regulators, a reset button, an ICSP header, and digital pins D0/D1 shared with the USB serial (UART). GPIO pins are programmed with pinMode, digitalWrite/digitalRead, analogRead and analogWrite (PWM). The Arduino IDE provides the editor, compiler and uploader.

## Arduino programming: sample code
LED and switch:

```c
void setup() { pinMode(13, OUTPUT); pinMode(2, INPUT); }
void loop() { int s = digitalRead(2); digitalWrite(13, s ? HIGH : LOW); }
```

DC motor: use a driver such as the L298N with direction pins and PWM for speed, e.g., analogWrite(9, speed). Stepper motor: use a driver such as ULN2003 or A4988 and output the step sequence in a loop with a short delay.

## IoT: introduction and building blocks
The Internet of Things is a network of physical devices with sensors, connectivity and processing that exchange data with users and applications. Basic components: devices/sensors, connectivity, gateways, cloud/analytics and user interface.

Building blocks: things, gateways, network, cloud services and applications. The IoT application framework provides device management, data acquisition, analytics, visualisation and integration. The **Internet gateway** connects local device networks (BLE, Zigbee, Wi-Fi) to the internet and translates protocols. **Edge IT** processes data near the source. **IoT service providers** offer platforms, while **IoT infrastructure** includes connectivity, cloud and security. **IoT development services** cover device, firmware and application development. **M2M** is direct machine-to-machine communication, often point-to-point; **IoT** adds cloud integration, analytics and user interaction.

## Role of cloud technology in IoT
Cloud computing is on-demand delivery of computing resources over the internet with pay-per-use. Service types: IaaS (virtual machines, e.g., EC2), PaaS (application platforms, e.g., Heroku) and SaaS (applications, e.g., Gmail). The cloud is needed in IoT to store large sensor data sets, run analytics and machine learning, manage devices at scale, provide remote access and integrate with user apps.

## Communication protocols: UART, I2C, SPI, USB
- **UART:** asynchronous serial with TX/RX lines, start/stop bits and configurable baud rate; simple and point-to-point.
- **I2C:** two-wire bus (SDA, SCL), multi-master/multi-slave with device addresses, open-drain lines with pull-ups; good for sensors.
- **SPI:** four-wire interface (MOSI, MISO, SCK, CS), full-duplex and fast, with multiple slaves selected by chip select; used for displays and memory cards.
- **USB:** host-device architecture over differential D+/D- lines, hot pluggable and fast; used for programming and peripherals.

## Quick self-check
1. Which microcontroller is on the Arduino Uno? - The ATmega328P.
2. Differentiate M2M and IoT. - M2M is direct machine communication; IoT is an internet-connected ecosystem with cloud analytics and user apps.
3. Which protocol uses SDA and SCL? - I2C.
