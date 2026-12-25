# INTERNET OF THINGS (ECT458) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 2 examines the components that make up an IoT device and system: how things are identified and addressed, how they sense and act, the hardware and software stack, and the characteristics required of IoT connectivity. These choices determine cost, power consumption and capability.

## Identification and addressing
Every IoT "thing" needs an identity so data can be attributed and devices addressed.

- **Electronic Product Code (EPC):** a global, unique identifier for physical objects, typically carried in an RFID tag; designed as a successor to the barcode for supply-chain tracking.
- **RFID:** radio-frequency identification using tags (passive, semi-passive, active) and a reader; the tag stores an identifier and is read wirelessly at short range.
- **Ubiquitous code (uCode):** a generic identifier scheme for linking real-world objects to networked information (an object-naming and resolution concept).
- **IPv4:** a 32-bit address, familiar but exhausted for directly addressing billions of devices.
- **IPv6:** a 128-bit address, giving a vast address space plus stateless autoconfiguration, well suited to large IoT deployments.

**Exam tip:** compare EPC/RFID (object identity) with IPv4/IPv6 (network addressing); IoT often links both.

## Sensors and actuators
- **Sensor:** converts a physical quantity (temperature, light, humidity, acceleration) into an electrical signal.
- **Actuator:** converts an electrical signal into physical action (motor, relay, valve, LED).
- Key characteristics: accuracy, resolution, range, sensitivity, drift, response time, power consumption and interface (analog or digital buses such as I2C/SPI).
- A sensor node combines sensing with processing and a radio.

## IoT hardware
Typical components:

- **Processing unit:** a microcontroller (low power, integrated peripherals) or an application processor for gateways.
- **Memory:** RAM for execution and flash for code and data.
- **Radio transceiver** for the chosen connectivity.
- **Sensors and actuators** with interface circuits.
- **Power supply:** battery, energy harvesting or mains, plus power-management ICs.
- **Gateway hardware** that aggregates device traffic and bridges it to the internet.

Development boards and modules (Arduino, Raspberry Pi, ESP32-class modules) speed up prototyping.

## IoT software
- **Operating systems:** real-time OSes (FreeRTOS, Zephyr, RIOT) or embedded Linux, providing scheduling, drivers and networking stacks.
- **Firmware:** code running on the device itself (bootloader, sensor drivers, protocol stack), often updated over the air.
- **Middleware:** sits between devices and applications, offering device management, message brokering, data storage and processing, security and interoperability.
- **Application software:** cloud or edge applications that analyse data and present services to users.

## Connectivity characteristics
A communication link is chosen against range, data rate, bandwidth, power consumption, latency, reliability, topology, cost and mobility. No single technology fits all: a battery sensor sending small packets may use LoRa or NB-IoT, while a camera uses Wi-Fi or LTE.

## Quick self-check
1. *Why is IPv6 important for IoT?* It provides a very large address space and auto-configuration, enough for billions of devices.
2. *What is the difference between a sensor and an actuator?* A sensor converts a physical quantity into an electrical signal; an actuator converts an electrical signal into physical action.
3. *Name the main IoT software layers.* Device OS/firmware, middleware, application software, plus cloud/edge data services.
