# Embedded Systems (MR405) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers how embedded systems communicate: parallel versus serial and wired versus wireless links, then the key serial protocols (I2C, CAN, FireWire, USB), parallel buses (PCI, AMBA) and wireless standards (IrDA, Bluetooth, IEEE 802.11).

## Parallel, serial and wireless communication
- **Parallel:** several bits transferred at once over separate lines - fast for short distances but expensive, bulky and prone to clock skew.
- **Serial:** bits sent one at a time - fewer wires, cheaper, better for long distances; differential signalling allows high speed.
- Also classify by **duplex** (simplex, half duplex, full duplex), **synchronism** (synchronous with a clock vs asynchronous with start/stop bits), and **topology** (point-to-point, bus, star).
- **Wireless** replaces the medium with radio or infrared, trading bandwidth and reliability for mobility and installation ease.

## I2C bus
- Two-wire bus: SDA (data) and SCL (clock), both open-drain with pull-up resistors.
- Master-slave, multi-master capable; 7-bit (or 10-bit) addressing.
- START and STOP conditions frame each transfer; every byte is acknowledged (ACK/NACK).
- Clock stretching lets a slave slow the master; speeds: 100 kbit/s standard, 400 kbit/s fast, 3.4 Mbit/s high-speed.
- Used for sensors, EEPROMs and peripherals on a board.

## CAN bus
- **Controller Area Network:** robust multi-master bus developed for automotive use.
- Differential pair CAN_H/CAN_L for noise immunity; message-oriented with 11-bit (standard) or 29-bit (extended) identifiers.
- Non-destructive bit-wise arbitration: a dominant (0) bit overrides recessive (1), so the highest-priority message wins.
- Strong error detection: CRC, acknowledgement, frame check and bit stuffing; faulty nodes switch off.
- Applications: cars, industrial control.

**Exam tip:** Differentiate I2C and CAN by wiring, topology, speed and application.

## USB and FireWire
- **USB:** host-centric, tiered-star topology; differential D+/D- pair; speeds 1.5 Mbit/s (low), 12 Mbit/s (full), 480 Mbit/s (high), 5+ Gbit/s (SuperSpeed); hot-pluggable with bus power and class drivers.
- **FireWire (IEEE 1394):** peer-to-peer serial bus with isochronous transfer, used for video and storage; supports higher sustained throughput without a host.

## Parallel protocols: PCI and AMBA
- **PCI:** 32/64-bit parallel bus with multiplexed address/data, central arbitration and plug-and-play configuration; PCI Express is its serial point-to-point successor.
- **AMBA (Advanced Microcontroller Bus Architecture):** ARM's on-chip bus standard - AHB (high-performance pipelined bus), APB (low-power peripheral bus) and AXI (advanced, burst-oriented). It is the de facto interconnect for SoC peripherals.

## Wireless protocols: IrDA, Bluetooth, IEEE 802.11
- **IrDA:** infrared, line-of-sight, short range, low cost - remote controls and short data links.
- **Bluetooth (IEEE 802.15.1):** 2.4 GHz ISM band, frequency hopping; piconet of one master and up to seven active slaves, scatternet by linking piconets; profiles define applications; Bluetooth Low Energy targets low-power devices.
- **IEEE 802.11 (Wi-Fi):** 2.4/5 GHz, CSMA/CA medium access; infrastructure mode (BSS with access point) or ad-hoc mode; family a/b/g/n/ac/ax; security via WPA2/WPA3.

**Exam tip:** A comparison table - range, data rate, topology, application - answers most protocol questions.

## Quick self-check
1. Which two lines make up an I2C bus? - SDA (data) and SCL (clock).
2. How does CAN resolve collisions? - Bit-wise arbitration: dominant bits override recessive, so the highest-priority message continues.
3. What is AMBA? - ARM's on-chip bus standard (AHB, APB, AXI) used to connect SoC components.
