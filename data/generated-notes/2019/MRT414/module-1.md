# IOT AND APPLICATIONS (MRT414) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Introduces what the Internet of Things is, how it is architected, and the vocabulary used to describe it: physical and logical design, functional blocks, communication models, enabling technologies and deployment templates.

## Definitions and Characteristics of IoT
**Definition:** IoT is a network of physical objects ("things") embedded with sensors, actuators, software and connectivity that collect and exchange data over the internet without human-to-human interaction.

Characteristics (remember them as a set):
- **Sensing** - each object perceives its environment.
- **Heterogeneity** - devices differ in hardware and protocols.
- **Interconnectivity** - objects communicate over networks.
- **Dynamic nature** - state changes rapidly with context.
- **Enormous scale** - billions of nodes, so management matters.
- **Safety and security** - privacy and trust are part of the design.

## IoT Architectural View
- Typically described in stages: **devices/sensing** (things) - **network/gateway** (connectivity) - **edge/cloud** (processing) - **application/services** (user value).
- Some texts add a **business model** layer on top.
- Edge processing reduces latency and bandwidth; the cloud provides storage and heavy analytics.

## Physical Design of IoT
- **Things** are the hardware: sensors, actuators, microcontrollers (Arduino, Raspberry Pi), transceivers and power sources.
- **Protocols** are the languages those things speak: link layer (802.15.4, BLE, Wi-Fi), network layer (IPv6/6LoWPAN), transport (TCP/UDP), application (MQTT, CoAP, HTTP).

## Logical Design of IoT
- Describes how communication and processing are organised, independent of concrete hardware.
- **IoT functional blocks:** Device, Communication, Services, Management, Security, Application.
- **IoT communication models:**
  - **Request-Response** - client asks, server answers (HTTP).
  - **Publish-Subscribe** - publishers send events to a broker; subscribers receive topics (MQTT).
  - **Push-Pull** - producer pushes to a queue; consumer pulls when ready.
  - **Exclusive Pair** - full-duplex two-way connection.
- **Enabling technologies:** sensing/actuation, machine-to-machine communication, cloud computing, big data analytics, augmented/virtual interfaces.

## IoT Levels and Deployment Templates
- A **level** describes the combination of devices, local or cloud processing and applications. Common texts define six levels, from a single node with a local app (Level 1) up to multiple nodes with cloud analytics and observer/controller apps (Levels 4-6).
- Choosing a level depends on scale, latency, connectivity and cost.

**Exam tip:** Draw the functional-block diagram and the four communication models - they recur in every IoT paper.

## Quick self-check
1. List four characteristics of IoT. - Sensing, heterogeneity, interconnectivity and dynamic nature (plus scale and security).
2. Which communication model does MQTT use? - Publish-subscribe through a broker.
3. Name the IoT functional blocks. - Device, communication, services, management, security and application.
