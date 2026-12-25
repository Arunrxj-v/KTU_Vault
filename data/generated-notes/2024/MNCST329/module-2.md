# Sensors and Devices (MNCST329) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from individual sensing hardware to the networked view of sensors: what the Internet of Things is, how sensors and actuators participate in it, and how IoT systems are structured physically and in software. It covers IoT definitions and characteristics, physical design and protocols, communication models, APIs, the IoT map device concept, and the factors driving sensor deployment.

## Definition and characteristics of IoT
The Internet of Things is a network of uniquely addressable physical objects ("things") embedded with sensing, actuation, processing and communication capability, connected to each other and to the internet to exchange data without direct human intervention.

Key characteristics:
- **Connectivity** - anything can be connected to the network, anytime, anywhere.
- **Heterogeneity** - devices differ in hardware, protocols and capabilities.
- **Dynamic change** - device state and topology change continuously.
- **Enormous scale** - billions of nodes generate huge volumes of data.
- **Safety, security and privacy** concerns rise with scale.

**Exam tip:** "Characteristics of IoT" is a standard 3-mark question; five bullets with one line each earn full marks.

## Sensors and actuators in IoT
Sensors (input) convert physical phenomena into data - temperature, light, motion, distance - while actuators (output) convert electrical commands into physical action, such as a motor turning, a valve opening or a relay switching. A closed-loop IoT node senses, decides and actuates.

## Physical design of IoT
The physical design describes the "things" and the protocols they speak:
- **Things:** sensors, actuators, MCUs, gateways.
- **Link layer protocols:** 802.3 (Ethernet), 802.11 (WiFi), 802.15.4 (ZigBee), Bluetooth, LoRa.
- **Network/internet layer:** IPv4/IPv6, 6LoWPAN, RPL.
- **Transport layer:** TCP, UDP.
- **Application layer:** HTTP, CoAP, MQTT, WebSocket.

**Exam tip:** be able to place each named protocol in its layer; questions often ask you to "list and explain the layers of the IoT protocol stack".

## IoT communication models and APIs
The four common communication models are:
1. **Request-response** - client asks, server answers (HTTP).
2. **Publish-subscribe** - publishers send to a topic broker; subscribers receive (MQTT).
3. **Push-pull** - a producer pushes data to consumers, or consumers pull it on demand.
4. **Exclusive pair** - two devices hold a dedicated full-duplex connection.

Communication APIs are the software interfaces that let applications talk to devices and services. **REST-based APIs** use HTTP methods (GET, PUT, POST, DELETE) on resources; **WebSocket APIs** provide full-duplex low-latency channels; **MQTT** is a lightweight messaging protocol. They matter because they standardise access to heterogeneous devices, enable interoperability, and decouple applications from hardware.

## IoT map device and deployment drivers
An IoT map device is a node that aggregates location and sensor context and maps it onto a service - for example, a vehicle tracker reporting position and status to a map dashboard. It functions by acquiring data, attaching identity and location, and forwarding it to a cloud service for display and analysis.

Primary factors driving sensor deployment include falling cost and size, low-power wireless connectivity, improved energy efficiency, cloud analytics, automation demand, and regulatory or safety requirements.

**Exam tip:** keep "physical design", "communication model" and "API" distinct - examiners like to mix them in one question.

## Quick self-check
1. State any three characteristics of IoT. Connectivity, heterogeneity and enormous scale (dynamic change, security also accepted).
2. Which protocol is the classic publish-subscribe choice for IoT? MQTT.
3. What is the difference between a REST API and a WebSocket API? REST is request-response over HTTP; WebSocket is a persistent full-duplex channel.
