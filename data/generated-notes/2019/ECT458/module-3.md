# INTERNET OF THINGS (ECT458) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 3 surveys the wireless technologies that connect IoT devices. Each technology trades off range, data rate, power and topology differently, so the module compares Zigbee, Bluetooth/BLE, Wi-Fi, cellular, LoRa, 6LoWPAN, NB-IoT and Sigfox.

## Zigbee
- **Key features:** IEEE 802.15.4 radio, 2.4 GHz, low power, mesh networking, up to ~250 kbps, short range (tens of metres per hop).
- **Architecture:** physical and MAC layers from 802.15.4, plus Zigbee network and application layers; device types are coordinator, router and end device.
- **Limitations:** low data rate, interference on 2.4 GHz, complex mesh management, limited interoperability between vendor profiles.

## Bluetooth
- **Stack:** radio, baseband, link manager, L2CAP, and upper profiles (SDP, RFCOMM, etc.).
- **Piconet:** one master with up to seven active slaves; **scatternet:** multiple piconets linked by shared devices.
- **Limitations:** short range, low throughput for classic Bluetooth, high discovery and connection times.

**Bluetooth Low Energy (BLE):** designed for very low power. Key features: short packets, fast connection, GATT services/characteristics, star topology, coin-cell operation. Architecture: controller (PHY, link layer) and host (L2CAP, ATT, GATT, GAP). Limitations: short range, modest throughput, limited mesh support.

## Wi-Fi (IEEE 802.11)
- **Key features:** high data rate, IP-native, widely deployed infrastructure, 2.4/5 GHz bands.
- **Limitations:** relatively high power consumption, congested spectrum, limited range, unsuitable for battery nodes in dense deployments.

## Cellular technology
- **GSM (2G):** circuit-switched voice plus GPRS/EDGE data; wide coverage, low data rate.
- **3G (UMTS):** higher data rates and packet switching.
- **4G LTE:** all-IP, high throughput, low latency, good for gateways and high-bandwidth devices.
- **Features:** wide area coverage, managed networks, roaming.
- **Limitations:** cost, power consumption, module complexity; not ideal for tiny battery devices.

## LoRa and LoRaWAN
- **LoRa:** a chirp-spread-spectrum physical layer in unlicensed bands; long range (kilometres), very low data rate, high link budget.
- **LoRaWAN architecture:** end devices -> gateways -> network server -> application server; device classes A, B and C trade latency against power.

## 6LoWPAN
- **Features:** IPv6 over low-power 802.15.4 links via header compression, fragmentation and neighbour discovery.
- **Protocol stack:** 802.15.4 PHY/MAC, 6LoWPAN adaptation layer, IPv6, UDP/RPL, and CoAP at the application layer.

## NB-IoT
- **Features:** narrowband cellular technology, deep coverage, low power, massive connection density, licensed spectrum.
- **Applications:** smart metering, asset tracking, environmental sensing, smart agriculture.

## Sigfox
- **Features:** ultra-narrowband, low data rate, long range, very low power, star topology with operator network.
- **Applications:** utility meters, supply-chain tracking, simple sensors.

## Quick self-check
1. *Which technology is best for a battery sensor sending a few bytes a day over kilometres?* LoRaWAN or NB-IoT.
2. *What is a scatternet?* Two or more Bluetooth piconets linked by a device participating in more than one.
3. *What does 6LoWPAN add to IEEE 802.15.4?* Header compression, fragmentation and IPv6 adaptation so IP can run over low-power links.
