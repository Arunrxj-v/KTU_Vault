# Sensors and Devices (MNCST329) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The final module looks at industrial sensing generations, integrated IoT sensors, sensor swarms, printed electronics and the IoT generation roadmap. It connects the electronic sensor family of earlier modules to the manufacturing and deployment trends shaping modern Industry 4.0 systems.

## Industrial sensors: first generation
First-generation industrial sensors (roughly the 1970s-1980s) were discrete electromechanical or analog devices - limit switches, pressure transmitters, thermocouples with 4-20 mA loops.

- Simple on/off or analog output with local indication.
- Bulky metal housings, two-wire loops, high power consumption.
- Low intelligence: no self-diagnosis or digital communication.
- Reliable but application-specific and expensive to wire.

**Exam tip:** "Key characteristics of first-generation IoT devices" - answer with discrete, analog, non-networked, no embedded intelligence.

## Advanced generation industrial sensors
Advanced-generation sensors add intelligence: microprocessors, digital fieldbus interfaces (HART, Profibus), self-diagnostics, configurable ranges and higher accuracy.

- Digital communication and remote configuration.
- Diagnostics, compensation and linearisation inside the sensor.
- Smaller, lower-power, more accurate and more reliable.
- Still typically wired and managed per device.

## Integrated IoT sensors
Integrated IoT sensors combine the sensing element, signal conditioning, ADC, MCU, connectivity (WiFi/BLE/LoRa) and often a battery in a single package or SoC.

- Plug-and-play network presence - each node has an IP or device address.
- Edge processing and secure communication.
- Characteristics: low power, compact, interoperable, cloud-ready.
- Trade-offs: security exposure, battery life and calibration drift over time.

**Exam tip:** distinguish integrated IoT sensors (sensing + compute + connectivity) from advanced-generation sensors (smart but often not networked).

## Sensor swarm
A sensor swarm is a network of many low-cost, collaborative sensor nodes that collectively observe an area - inspired by insect swarms.

- **Distributed sensing:** many simple nodes cover more space than one expensive sensor.
- **Self-organisation and redundancy:** nodes communicate, route data and compensate for failures.
- **Emergent coverage:** the swarm's combined picture exceeds any single node's view.
- Applications: environmental monitoring, agriculture, smart cities, structural health and defence.

## Printed electronics
Printed electronics are devices fabricated by depositing functional inks (conductive, semiconductive, dielectric) on flexible substrates (paper, plastic, textile) using techniques such as inkjet, screen and gravure printing.

- **Characteristics:** flexible, lightweight, thin, low-cost, roll-to-roll mass production, compatible with disposable products.
- **Limitations:** lower performance and density than silicon CMOS, limited lifetime and encapsulation needs.
- **Applications:** RFID tags, flexible displays, printed solar cells, wearable sensors, smart packaging and e-textiles.

**Exam tip:** "What are printed electronics and their main characteristics?" - list flexible, lightweight, low-cost, large-area, low-temperature fabrication.

## IoT generation roadmap
The roadmap traces IoT evolution through generations: from early RFID and sensor networks (generation 1), through internet-connected smart devices (generation 2), to edge-intelligent, autonomous and AI-enabled systems (generation 3 and beyond). Each generation adds connectivity, intelligence, miniaturisation and security - with printed and integrated sensors expected to enable low-cost, ubiquitous and disposable IoT nodes.

## Quick self-check
1. What distinguishes integrated IoT sensors from advanced-generation sensors? IoT sensors embed connectivity and edge compute in the package.
2. State two advantages and two limits of printed electronics. Advantages: flexible, low-cost; limits: lower performance, limited lifetime.
3. What is a sensor swarm? A collaborative network of many low-cost nodes that collectively sense an area.
