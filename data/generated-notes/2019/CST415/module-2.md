# Introduction To Mobile Computing (CST415) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the wireless communication foundation beneath mobile computing: how signals travel, how cellular and local-area networks are organised, and how multiple users share a medium.

## Wireless transmission fundamentals
Wireless communication carries information on electromagnetic waves instead of wires.

Key points:
- Radio waves, microwaves, infrared, and visible light are the common carriers.
- Frequency determines propagation: lower frequencies diffract around obstacles, higher frequencies allow more bandwidth but need line of sight.
- Modulation encodes bits onto a carrier using amplitude, frequency, or phase, or combinations such as QAM.
- Spread spectrum (DSSS, FHSS) spreads a signal over a wide band to improve robustness and spectrum sharing.

**Exam tip:** Relate frequency to the trade-off between range/penetration and available bandwidth.

## Cellular networks
A cellular system divides geography into cells, each served by a base station, so frequencies can be reused at a distance.

- **Frequency reuse** increases capacity; the reuse factor depends on interference tolerance.
- **Handoff** transfers a session between cells as the user moves.
- **Generations:** 1G analogue voice, 2G digital voice and SMS, 3G mobile data, 4G LTE broadband, 5G high rate and low latency.

**Exam tip:** Explain frequency reuse and handoff - they are the two classic cellular concepts.

## Wireless LAN and personal-area networks
- **IEEE 802.11 (Wi-Fi):** infrastructure mode with an access point, and ad hoc mode; uses CSMA/CA because wireless stations cannot reliably detect collisions.
- **Bluetooth (IEEE 802.15):** short-range personal-area networking for peripherals; a piconet has one master and several slaves.
- **ZigBee** and similar standards serve low-power sensor networks.

## Medium access control
Because the medium is shared, MAC protocols decide who transmits and when.

- **CSMA/CA:** listen, wait a random backoff, transmit, and confirm with acknowledgements.
- **TDMA / FDMA / CDMA:** divide the medium by time, frequency, or code.
- Hidden-terminal and exposed-terminal problems motivate virtual carrier sensing with RTS/CTS.

## Satellite and wide-area wireless
Satellite links give broad coverage to remote areas at the cost of high latency. Cellular data networks and wireless MAN technologies connect larger regions.

## Quick self-check
1. Why does 802.11 use CSMA/CA rather than CSMA/CD? - Wireless stations cannot reliably detect collisions while transmitting.
2. What is frequency reuse in a cellular network? - Reusing the same frequencies in distant cells to increase capacity.
3. What is a handoff? - Transferring a connection from one base station to another as the user moves.
