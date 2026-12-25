# IOT AND APPLICATIONS (MRT414) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Surveys the protocol standards that unify IoT communication: IEEE 802.15.4 and its evolution, Modbus, ZigBee, LoRaWAN, LTE-M, NB-IoT, the IP-based network layer and next-generation protocols.

## IEEE 802.15.4
- Standard for low-rate, low-power wireless personal area networks (LR-WPAN).
- **Physical layer:** frequency bands (868 MHz, 915 MHz, 2.4 GHz), modulation (e.g. DSSS/OQPSK at 2.4 GHz), 250 kbps at 2.4 GHz, channel access.
- **Media access control (MAC) layer:** CSMA/CA contention access, beacon-enabled superframes with guaranteed time slots, framing, 16-bit short or 64-bit extended addressing, ACK and retransmission.
- **Uses:** base for ZigBee, 6LoWPAN and Thread; industrial sensing, home automation, smart metering.
- **Future:** 802.15.4e (enhanced MAC with deterministic TSCH scheduling) and 802.15.4g (SUN physical layer for long-range, low-power smart utility networks).

## Modbus
- Simple master-slave (client-server) application-layer protocol from industrial automation.
- Serial (RTU/ASCII) or Modbus TCP; registers are read and written by function codes (coils, discrete inputs, holding and input registers).
- Lightweight and widely supported in PLC/SCADA systems; it has no built-in security and needs a protected network.

## ZigBee
- Built on IEEE 802.15.4; low power, mesh networking.
- **Architecture:** physical layer (802.15.4 PHY), MAC (802.15.4 MAC), network layer (ZigBee), application support sublayer (APS) and application framework/objects.
- Roles: coordinator (forms the network), router, end device.
- Topologies: star, tree, mesh. Used in home and building automation, lighting and HVAC.

## LoRaWAN
- Low-power wide-area network (LPWAN) built on LoRa chirp-spread-spectrum modulation.
- **Standardisation and alliances:** LoRa Alliance; an open specification.
- **Physical layer:** sub-GHz ISM bands, kilometres of range, very low data rate.
- **MAC layer:** ALOHA-style uplinks; device classes A (default receive windows), B (beacon slots) and C (always listening); adaptive data rate.
- **Topology:** star-of-stars - end devices to gateways, gateways to the network server.

## LTE-M and NB-IoT
- **LTE-M (Cat-M1):** cellular LPWAN, 1.4 MHz bandwidth, about 1 Mbps, supports voice, mobility and connected-mode operation with good latency.
- **NB-IoT:** narrowband (200 kHz), very low data rate, deep coverage and long battery life, no handover - best for static meters and sensors.

## Network Layer and Next-Generation Protocols
- IP is the interoperability layer: **6LoWPAN** compresses IPv6 headers over 802.15.4; **RPL** routes over low-power lossy networks; **CoAP** is an HTTP-like RESTful protocol over UDP for constrained devices; **MQTT** offers publish-subscribe over TCP.
- Next generation: Thread, Matter and IPv6 over LPWAN with SCHC compression converge toward end-to-end IP.

**Exam tip:** For "compare protocols" questions, tabulate range, data rate, power, topology and application.

## Quick self-check
1. Which ZigBee device forms the network? - The coordinator.
2. LTE-M versus NB-IoT? - LTE-M gives higher data rate, mobility and voice; NB-IoT gives narrower bandwidth, deeper coverage and longer battery life for static devices.
3. What does 6LoWPAN do? - Header compression and fragmentation to carry IPv6 over IEEE 802.15.4.
