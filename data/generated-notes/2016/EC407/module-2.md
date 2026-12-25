# Computer Communication (EC407) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the physical transmission media and the data link layer services that turn a raw medium into a reliable link between neighbours. It then examines medium access control for Ethernet and wireless LANs.

## Physical Layer: Transmission Media
- **Guided media:** coaxial cable (high bandwidth, shielded, used in cable TV), twisted pair - UTP categories 5e/6 and STP (cheap, LAN cabling, subject to crosstalk), and fiber optic cable (very high bandwidth, immune to EMI, long distance).
- **Unguided media:** radio, microwave and infrared through free space.
Key media characteristics are bandwidth, attenuation, noise immunity, cost and installation ease. Twisted pair mitigates crosstalk by twisting conductors; shielding grounds an outer conductor.

## Data Link Layer: Framing and Flow Control
The data link layer delivers frames between adjacent nodes.
- **Framing:** divides the bit stream into frames, using character count, byte stuffing (flag bytes with escape), or bit stuffing. Framing also detects boundaries at the receiver.
- **Flow control:** prevents a fast sender from overrunning a slow receiver.
  - **Stop-and-wait:** send one frame, wait for ACK; simple but wastes bandwidth on high-delay links.
  - **Sliding window:** allow up to W unacknowledged frames; with window W the utilisation is W·Tt/(Tt + 2Tp) for stop-and-wait W = 1. GBN retransmits whole windows; selective repeat retransmits only lost frames.
- **Error control:** automatic repeat request (ARQ) combines error detection, ACKs, timers and retransmission.

## Error Detection and HDLC
- **Checksum:** add words with one's complement arithmetic; the receiver verifies the sum; weak but cheap.
- **CRC:** treat the frame as a polynomial and divide by a generator polynomial G(x); the remainder is appended. The receiver divides and expects zero remainder. CRC-32 detects most common errors.
- **Bit stuffing** inserts a 0 after five consecutive 1s so the flag 01111110 cannot appear in data.
- **HDLC:** bit-oriented protocol with flag, address, control, information and FCS fields; supports normal response (NRM), asynchronous balanced (ABM), and I/S/U frame types.

## Media Access Control
- **Ethernet (IEEE 802.3):** CSMA/CD - carriers are sensed, collisions detected, and a jam signal plus random backoff follows. Ethernet frames have a 7-byte preamble, SFD, destination/source MAC, type/length, payload and FCS; minimum frame 64 bytes.
- **Logical Link Control (802.2):** provides connectionless or connection-oriented service above MAC.
- **Wireless LAN (802.11):** uses CSMA/CA with a distributed coordination function, ACKs, and optional RTS/CTS to reduce hidden-terminal collisions; headers include frame control, addresses and sequence control.
**Exam tip:** compare CSMA/CD (wired) with CSMA/CA (wireless) and explain why collision detection is impractical in wireless.

## Quick self-check
1. Why is CRC stronger than a checksum? - It uses polynomial division and detects burst errors reliably.
2. What is bit stuffing used for? - To prevent flag sequences from appearing inside HDLC data frames.
3. Why does 802.11 use CSMA/CA instead of CSMA/CD? - A wireless station cannot reliably detect collisions while transmitting, so it avoids them by reservation and ACKs.
