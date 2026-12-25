# Wireless Networks And Iot Applications (CST386) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module looks at the Internet of Things as a system: its architectural views, the technology behind it, how machines communicate (M2M), where it is applied, and how data and devices are managed. It then covers the principles of web connectivity - the protocols connected devices use - and the basics of Internet addressing in IoT.

## IoT Architectural View
A common layered view:
- **Perception/physical layer:** sensors, actuators and devices that interact with the world.
- **Network layer:** connectivity (Wi-Fi, BLE, 802.15.4, LoRa, cellular), gateways and routing.
- **Processing/middleware layer:** data processing, storage, analytics and device management.
- **Application layer:** user-facing services (smart home, health, agriculture).
Alternative views are the 5-layer model (objects, object abstraction, service management, application, business) and cloud/edge/fog splits, where edge processing reduces latency and bandwidth.

## Technology Behind IoT and Server-End Technology
Device technology includes microcontrollers, radios, sensors, actuators and energy sources. **Server-end technology** includes cloud/edge compute, databases (SQL, NoSQL, time-series), message brokers, analytics engines, APIs and dashboards, plus device registries and security services. Middleware hides heterogeneity, translating protocols and managing identities, scalability and reliability.

## Sources of IoT and M2M Communication
Sources of data: sensors, actuators' feedback, RFID tags, smart meters, vehicles, wearables, mobile phones, social/media feeds and enterprise systems.
**M2M** (machine-to-machine) is direct communication between devices, typically using cellular networks, often without human involvement. IoT extends M2M with Internet protocols, cloud services and analytics. M2M communication patterns: device-to-device, device-to-cloud, device-to-gateway, and cloud-to-cloud through APIs.

## IoT Application Areas and Examples
- **Smart home:** lighting, locks, thermostats (Google Nest), smart speakers.
- **Smart city:** traffic control, street lighting, waste management, parking.
- **Healthcare:** wearables (heart rate, glucose), remote monitoring, asset tracking.
- **Agriculture:** soil moisture, weather stations, drones.
- **Industry 4.0:** predictive maintenance, machine monitoring.
- **Transport:** fleet tracking, connected cars.
- **Energy:** smart grids and meters.
Example: a smart irrigation system reads soil moisture, decides with a rule or ML model, and opens a valve while reporting to a dashboard.

## IoT Data Management and Device Management Gateways
Data management covers ingestion, validation, storage, retention, processing and access control. Device management includes provisioning, identity, configuration, firmware updates (OTA), monitoring, diagnostics and decommissioning.
A **gateway** bridges local devices and the Internet: it translates protocols (e.g. Zigbee to MQTT/HTTP), aggregates data, filters at the edge, caches during outages and can host security functions. It protects constrained devices from direct Internet exposure.

## Design Principles for Web Connectivity
- Use open, standard protocols and REST-style resources with uniform interfaces.
- Keep device payloads small and binary-friendly; minimise round trips.
- Favour event-driven delivery (publish/subscribe) over polling.
- Handle intermittent connectivity with caching, queues and idempotent operations.
- Prioritise security by design: authentication, encryption, least privilege.
- Support scalability via stateless servers and horizontal scaling.

## Web Communication Protocols for Connected Devices
- **HTTP/REST:** request-response, verbose headers, good for infrequent updates.
- **MQTT:** lightweight publish/subscribe over TCP with a broker; topics, QoS 0/1/2, retained messages and last will - ideal for telemetry.
- **CoAP:** REST over UDP for constrained devices, with compact headers, observe mode and block-wise transfer.
- **AMQP:** robust messaging for enterprise back ends.
- **WebSocket:** full-duplex channel, useful for dashboards.
- **XMPP:** XML messaging used in some home automation platforms.

## Web Connectivity using Gateways and Internet Connectivity
A gateway exposes local devices through a web API or broker: device -> gateway (local protocol) -> Internet (MQTT/HTTP) -> cloud platform. Connectivity options include Wi-Fi, Ethernet, cellular (2G/3G/4G/5G, NB-IoT), LoRaWAN and satellite. Internet-based communication uses IP end to end; gateways may terminate or proxy the connection.

## IP Addressing in IoT
Every Internet node needs an address: **IPv4** (32-bit, exhausted, relies on NAT) and **IPv6** (128-bit, huge address space, stateless autoconfiguration via SLAAC, built-in security support). Constrained nodes use 6LoWPAN header compression over 802.15.4, RPL routing for low-power meshes, and CoAP for application data. Address assignment can be DHCP or SLAAC; NAT remains common in home gateways. IP end-to-end connectivity simplifies integration but exposes devices to Internet threats, so firewalls and segmentation are essential.
**Exam tip:** Compare MQTT, CoAP and HTTP in a table (transport, model, overhead, use case).

## Quick self-check
1. *Name the four typical layers of an IoT architecture.* - Perception, network, processing/middleware and application.
2. *Which protocol is publish/subscribe over TCP with a broker?* - MQTT.
3. *Why is IPv6 important for IoT?* - Its 128-bit space provides addresses for billions of devices, with autoconfiguration and simplified end-to-end connectivity.
