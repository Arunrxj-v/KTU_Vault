# IoT Architecture (MNCST429) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module examines the protocol stack that carries IoT data from device to application. It focuses on the dominant application-layer protocols, MQTT and CoAP, and surveys the wireless technologies used in the access network.

## Layered view
IoT reuses the TCP/IP model: a link layer (IEEE 802.15.4, IEEE 802.11, Bluetooth LE, LoRa), an adaptation layer (6LoWPAN compresses IPv6 headers over low-power links), transport (UDP, TCP, TLS, DTLS) and an application layer (MQTT, CoAP, AMQP, HTTP). Constrained devices motivate short headers, UDP-based transports and compact payload formats such as CBOR or Protobuf.

## MQTT
Message Queuing Telemetry Transport is a lightweight publish/subscribe protocol over TCP. Its components are the client, the broker, a topic hierarchy and optional sessions. Important features:
- QoS 0 (at most once), QoS 1 (at least once) and QoS 2 (exactly once, via a four-message handshake).
- Retained messages that give late subscribers the last value.
- Last Will and Testament, which notifies others when a client disconnects unexpectedly.
- Persistent sessions that queue messages for sleeping clients.

Example topic: `home/livingroom/temperature`. Strengths: many-to-many decoupling and low protocol overhead. Weaknesses: the broker is a central dependency and TCP is relatively heavy for sleepy devices.

## CoAP
The Constrained Application Protocol is a REST-style request/response protocol over UDP (RFC 7252). GET, POST, PUT and DELETE map to resources identified by URIs. Messages are confirmable or non-confirmable, and the Observe option enables subscriptions. It supports block-wise transfer for large payloads and DTLS for security. Strengths: very low overhead and good for constrained, sleepy devices. Weaknesses: a smaller broker ecosystem and UDP traversal issues across some networks.

## Other protocols and technologies
- AMQP: reliable message queuing, common in enterprise back ends.
- HTTP/REST: ubiquitous and simple, but verbose; good for APIs, not constrained devices.
- Bluetooth LE: short-range personal-area links using GATT profiles.
- Zigbee and Thread: low-power meshes built on IEEE 802.15.4.
- LoRaWAN: long range, low bitrate, star topology through gateways; suited to metering and agriculture.
- NB-IoT and LTE-M: cellular low-power wide-area networks.
- Matter: an application-layer standard for smart-home interoperability over Thread or Wi-Fi.

## The gateway role
Gateways bridge non-IP field buses to IP, translate protocols (for example Modbus to MQTT), buffer data during outages, and enforce security policies such as certificate termination and access control.

**Exam tip:** Compare MQTT and CoAP on transport, interaction pattern, QoS and typical use case, and be able to pick a wireless technology from a range/power description.

## Quick self-check
1. Which transport does each of MQTT and CoAP use? -> MQTT uses TCP; CoAP uses UDP.
2. What does QoS 2 guarantee? -> Exactly-once delivery, using a four-part handshake.
3. Which technology suits a battery sensor on a long-range, low-data link? -> LoRaWAN (or NB-IoT).
