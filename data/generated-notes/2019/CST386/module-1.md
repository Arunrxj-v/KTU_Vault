# Wireless Networks And Iot Applications (CST386) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the Internet of Things from the wireless-networking angle. It covers network topologies and types, the standards bodies and protocol stacks that organise IoT communication, the main short-range radio technologies (Bluetooth, 802.15.4, Zigbee, Thread, Wi-Fi) and the low-power long-range options (6LoWPAN, IPv6, LoRaWAN).

## Internet of Things and Wireless IoT
The Internet of Things is a network of physical objects ("things") with sensing, actuation, processing and communication capability, connected to the Internet to exchange data with users and other machines. The **role of things** is to perceive the environment and act on it; the **Internet** provides global addressing, transport and services. **Wireless IoT** removes cabling, enabling mobility, cheap deployment and battery-powered devices, at the cost of limited bandwidth, interference, and strict energy constraints.

## Network Topologies and Types
- **Topologies:** point-to-point, star (all nodes to a hub - simple, single point of failure), mesh (multi-hop, self-healing, higher latency), tree (hierarchical, common in Zigbee), bus and ring (rarely wireless in IoT).
- **Types by scale:** PAN (personal, ~10 m), LAN (building/campus), MAN (city), WAN (global). LPWAN is a wide-area class for low power, low bit rate devices. Body area networks (BAN) connect wearables.

## Wireless Standards and Protocol Stack
Standards (IEEE 802.15.4, 802.11, Bluetooth SIG, IETF RFCs, ITU-T, LoRa Alliance) guarantee interoperability and economies of scale.
- **OSI model:** 7 layers - physical, data link, network, transport, session, presentation, application.
- **TCP/IP model:** network access, internet, transport, application.
- **IEEE 802 reference model:** physical layer plus data link split into logical link control (LLC) and medium access control (MAC).
- **IoT protocols by layer:** link - 802.15.4, BLE, Wi-Fi, LoRa; network - 6LoWPAN, IPv6, RPL; transport - UDP, TCP; application - MQTT, CoAP, HTTP, AMQP.
IoT stacks favour UDP-based lightweight protocols because compact frames and low power matter more than reliability at the transport layer.

## Bluetooth
Bluetooth is a 2.4 GHz, short-range (class 2 typically 10 m), frequency-hopping wireless technology.
- **Transceiver/frequency channels:** 79 channels of 1 MHz in Classic; BLE uses 40 channels of 2 MHz.
- **Access and spread spectrum:** FHSS (Classic) or GFSK with adaptive hopping (BLE); piconet with one master and up to seven active slaves, plus scatternets.
- **Modulation and data rate:** GFSK; Classic up to ~2-3 Mbps, BLE ~1-2 Mbps.
- **Error correction/detection:** CRC, ARQ, forward error correction in some modes.
- **Topology:** star-like piconet; BLE supports broadcast, connections and mesh.
BLE is optimised for very low energy (beacons, wearables).

## IEEE 802.15.4 and Zigbee
IEEE 802.15.4 defines the PHY (868/915 MHz, 2.4 GHz) and MAC for low-rate, low-power personal area networks: CSMA/CA, acknowledged frames, short 16-bit and extended 64-bit addresses, star and peer-to-peer topologies, typically 250 kbps at 2.4 GHz.
**Zigbee** builds the network and application layers on top: coordinator, routers and end devices; mesh routing (AODV-like), cluster-library application profiles. It is used in home automation, lighting and metering. **Thread** uses 802.15.4 with IPv6/6LoWPAN and a mesh, targeting smart-home IP connectivity. **ITU G.9959** (Z-Wave PHY/MAC) underlies **Z-Wave**, a proprietary sub-GHz mesh used for home automation.

## Wi-Fi, 6LoWPAN, IPv6 and LoRaWAN
- **Wi-Fi (IEEE 802.11):** high throughput (hundreds of Mbps to Gbps), star topology around an access point; power-hungry but ubiquitous. Wi-Fi HaLow (802.11ah) targets low-power IoT in sub-GHz bands.
- **6LoWPAN:** adaptation layer that compresses IPv6 headers and fragments packets so IPv6 fits over 802.15.4's small frame size.
- **IPv6:** 128-bit addresses solve address exhaustion and enable end-to-end addressing for devices.
- **LoRaWAN:** long-range, low-power wide-area network using chirp spread spectrum (LoRa) at sub-GHz ISM bands; star-of-stars topology (end devices - gateways - network server); adaptive data rate, device classes A/B/C trading latency for power. Ranges of kilometres at a few kbps make it suitable for smart meters, agriculture and asset tracking.
**Exam tip:** For each technology, be ready to state band, range, data rate and topology - comparison tables are frequent exam questions.

## Quick self-check
1. *Why do IoT stacks often use UDP instead of TCP?* - Lower overhead and latency, smaller headers and no connection state, which saves energy; reliability is handled by the application if needed.
2. *What does 6LoWPAN do?* - It compresses IPv6 headers and fragments packets to carry IP over 802.15.4.
3. *Compare Zigbee and LoRaWAN in one line.* - Zigbee is short-range mesh using 802.15.4, while LoRaWAN is long-range, low-data-rate star-of-stars using LoRa.
