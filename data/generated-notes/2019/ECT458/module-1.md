# INTERNET OF THINGS (ECT458) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the Internet of Things: what it is, what makes an IoT device different from an ordinary computer, how IoT systems are architected, how machine-to-machine communication relates to IoT, and where the technology is applied. The emphasis is on the big picture and the vocabulary that later modules build on.

## Definition of IoT
The Internet of Things is a network of physical objects ("things") embedded with sensors, actuators, software and network connectivity that collect and exchange data over the internet, enabling remote sensing, monitoring and control.

- Things have a unique identity and can communicate without human intervention.
- IoT combines sensing, communication, computing and actuation.
- The goal is data-driven services and automation, not just connectivity.

**Exam tip:** define IoT as "sensing + connectivity + intelligence + actuation" and give one concrete example such as a smart meter.

## Characteristics of IoT devices
IoT devices are constrained compared with general-purpose computers:

- **Power:** often battery powered or energy harvested; the energy budget dominates design, so low-power radios and duty cycling are used.
- **Computation:** limited CPU and memory; many devices use microcontrollers (MCUs) rather than application processors.
- **Size and cost:** small, cheap, and deployed in large numbers.
- **Unreliable connectivity:** low bandwidth, lossy links, intermittent network.
- **Heterogeneity:** different hardware, protocols and vendors must interoperate.

## IoT architectural view
A common layered view:

1. **Perception (sensing) layer** - sensors, actuators and edge devices.
2. **Network layer** - connectivity (Wi-Fi, cellular, LoRa, and so on).
3. **Middleware layer** - data processing, storage, device management, interoperability.
4. **Application layer** - domain services such as smart home or health.

**Middleware-based architecture:** a middleware layer sits between applications and heterogeneous devices, hiding hardware and protocol differences and offering common services (messaging, discovery, data management, security). It simplifies application development and integration.

**Service-oriented architecture (SOA):** system functions are exposed as loosely coupled, discoverable services with standard interfaces, and applications compose those services. Benefits include reuse, interoperability and loose coupling.

## M2M communication and IoT
M2M (machine-to-machine) is direct communication between machines, often over cellular links, typically point-to-point and closed. IoT extends M2M with internet-based open networking, cloud analytics, many-to-many integration and human-facing applications. M2M focuses on the communication; IoT focuses on the service.

## Application areas
- **Energy management and smart grid:** smart meters, load monitoring, demand response, grid fault sensing.
- **Home:** smart lighting, appliances, security and energy management.
- **Cities:** traffic management, smart parking, street lighting, waste collection.
- **Environment monitoring:** air and water quality, weather, flood detection.
- **Agriculture:** soil moisture, precision irrigation, livestock tracking.
- **Supply chain and customer monitoring:** RFID tracking, cold-chain monitoring, asset location.

## Quick self-check
1. *What are the three building blocks of an IoT device?* Sensing, processing/communication and actuation.
2. *How does IoT differ from M2M?* IoT adds internet protocols, cloud services and many-to-many human-facing applications, while M2M is mostly direct point-to-point machine communication.
3. *What does middleware do in an IoT architecture?* It hides device heterogeneity and provides common services (messaging, discovery, data management, security) between applications and devices.
