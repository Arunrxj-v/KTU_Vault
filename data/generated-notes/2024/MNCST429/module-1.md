# IoT Architecture (MNCST429) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces the Internet of Things as a system of sensing, communicating and acting devices, and explains why architecture matters. It covers the core building blocks of an IoT solution and the design principles that shape how those blocks are organised into a coherent system.

## What is the Internet of Things?
IoT is a paradigm in which everyday physical objects are equipped with sensing, actuation, computation and communication capability so that they can collect and exchange data over a network with minimal human intervention. Architecture is the set of decisions about which components exist, what each one is responsible for, and how they interact.

Key points:
- IoT is about cyber-physical integration, not connectivity alone: the physical world is measured, and the digital world decides and acts.
- A "thing" can be a sensor, machine, vehicle, building, or even a person with a wearable.
- Value comes from the data and the services built on it, not from the device itself.
- Architectures must balance quality attributes such as latency, scalability, security and cost.

**Exam tip:** Distinguish an IoT *device* (a thing with sensing and communication) from an IoT *system* (devices + network + platform + application + users).

## Core building blocks
Every IoT system can be decomposed into a small set of responsibilities:
1. Sensing devices that generate data from the physical world.
2. Actuators that change the physical world (motors, valves, relays).
3. Connectivity that moves data (Wi-Fi, cellular, LoRa, Ethernet).
4. Gateways that translate protocols, aggregate traffic and buffer during outages.
5. Platform and cloud services that store, process and analyse data.
6. Applications and user interfaces that deliver value to people or machines.
7. Management and security services that cut across all of the above.

A useful exercise is to identify each block in a familiar product, such as a smart thermostat: temperature sensor, relay actuator, Wi-Fi, home router, vendor cloud, phone app, and firmware-update service.

## Architectural concerns
Heterogeneity: devices differ in hardware, operating system and protocol, so abstraction is essential. Scalability: a pilot with ten devices should conceptually grow to millions. Interoperability: components from different vendors must cooperate through standards. Resource constraints: limited energy, memory and bandwidth demand lightweight protocols. Security and privacy: exposed devices are attractive targets and often hold sensitive data. Reliability and real-time behaviour: industrial control loops may need millisecond responses, while a soil sensor may report hourly. Manageability: provisioning, monitoring and remote update must be designed in. Availability, maintainability and total cost also drive decisions.

## Design principles
- Separation of concerns through layering.
- Modularity and loose coupling, for example publish/subscribe messaging.
- Abstraction at interfaces so components can be replaced independently.
- Open standards and API-first design to avoid vendor lock-in.
- Security by design and privacy by default.
- Scalable naming, addressing and discovery.

A tiny example ties these together: a temperature sensor publishes to an MQTT topic, an edge gateway filters readings, the cloud stores them in a time-series database, and an application renders a dashboard and raises an alert. Each responsibility sits in a separate component, so any one can be upgraded alone.

## Quick self-check
1. Name the six main building blocks of an IoT system. -> Devices/sensors, actuators, connectivity, gateways, platform/cloud, applications (plus cross-cutting management and security).
2. Why is heterogeneity a central architectural concern? -> Devices and protocols vary widely, so interoperability requires abstraction and standards.
3. What does "security by design" mean? -> Security is a property built into the architecture from the start rather than added afterwards.
