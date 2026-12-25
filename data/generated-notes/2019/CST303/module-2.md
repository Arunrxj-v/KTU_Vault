# Computer Networks (CST303) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the data link layer - framing, error detection and correction, and reliable delivery with sliding windows - plus the MAC sublayer that decides who transmits on a shared medium (Ethernet, 802.11) and the internetworking devices that connect LANs.

## Data Link Layer Design Issues
The DLL turns the raw bit stream into a reliable link between adjacent nodes:
- **Framing:** group bits into frames - character count, byte stuffing with flags, bit stuffing (in HDLC, insert 0 after five 1s).
- **Error control:** detect and correct corrupted frames (checksums, CRC, retransmission).
- **Flow control:** prevent a fast sender from swamping a slow receiver.
- Services offered: unacknowledged connectionless, acknowledged connectionless, acknowledged connection-oriented.

## Error Detection and Correction
- **Parity:** a single bit detects odd numbers of errors only.
- **Hamming code (correction):** redundant check bits at positions 1, 2, 4, 8...; the syndrome locates the bit in error. For m data bits, r check bits require m + r + 1 ≤ 2^r.
- **CRC (detection):** treat data as a polynomial, append remainders modulo a generator polynomial (e.g. CRC-32); widely used in Ethernet.
- **Checksum:** used in IP/UDP - add words with end-around carry, transmit the complement.
- *Detection* asks "is something wrong?" (CRC, checksum); *correction* asks "what is wrong?" (Hamming, or retransmission).

**Exam tip:** Work a small Hamming example and a bit-division CRC - both are common numerical questions.

## Sliding Window Protocols
The sender may have up to a window of W outstanding unacknowledged frames; the receiver's window controls buffering.
- **Stop-and-wait:** W = 1, simple but limited by bandwidth-delay product (utilisation = 1/(1+2a)).
- **Go-back-N:** receiver accepts only in-order frames; on loss, the sender retransmits from the lost frame - needs sequence numbers ≥ 2^n for a window n.
- **Selective repeat:** retransmit only lost frames; receiver buffers out-of-order frames.
- Error recovery uses timeouts and ACKs (with NAKs optionally).

## HDLC (High-Level Data Link Control)
A bit-oriented protocol using flags `01111110` with bit stuffing. Frame format: Flag | Address | Control | Information | FCS | Flag.
- **Frame types:** I-frames carry data, S-frames carry supervisory info (ACK, NAK), U-frames manage the link.
- Supports normal response mode (primary/secondary) and asynchronous balanced mode (two combined stations).

## MAC Sublayer: Channel Allocation
- **Static allocation** (FDM/TDM) wastes capacity when a station has nothing to send.
- **Dynamic allocation** must answer: how much to send, when, in what order (the "five main assumptions" model - N independent stations, Poisson arrival λ, collision costs, etc.). LANs with M stations, throughput S = MλR.

## Multiple Access Protocols
- **ALOHA:** transmit whenever - pure ALOHA has 18.4% max efficiency, slotted ALOHA 36.8%.
- **CSMA:** sense the channel before sending; CSMA/CD adds collision detection (Ethernet) - efficiency improves with a = propagation/transmission ratio.
- **CSMA/CA** (wireless): avoid collisions, use ACKs, since collisions cannot be heard while transmitting.
- **Collision-free:** bit-map, binary countdown, token passing, reservation.
- **Ethernet MAC:** 1-persistent CSMA/CD with exponential backoff.

## Ethernet and IEEE 802.11 WLAN
- **Ethernet (802.3):** frame = preamble, destination, source, type/length, payload (46-1500 B), CRC. Minimum frame 64 bytes so collisions are detectable; 10 Mbps → 10 Gbps variants.
- **802.11:** uses CSMA/CA with DIFS/SIFS interframe spacing, optional RTS/CTS to solve the hidden station problem; infrastructure mode (access points) and ad hoc mode; WEP/WPA security.

## Bridges, Switches and Internetworking Devices
- **Repeater:** physical layer, regenerates and extends the signal.
- **Hub:** multiport repeater, one collision domain, broadcasts every frame.
- **Bridge (and layer-2 switch):** connects 802.x LANs, forwards frames by learning MAC addresses, splits collision domains - but not broadcast domains. Spanning tree prevents loops.
- **Router:** network layer, routes packets between networks, separates broadcast domains.
- **Gateway:** connects dissimilar protocol stacks (any layer), e.g. an application gateway translating between two systems.
- **Bridge from 802.x to 802.y:** must handle different frame formats, data rates and MTUs - encapsulation, translation or transparent spanning-tree approaches.

## Quick self-check
1. **What does a bit-stuffing receiver do?** - After five consecutive 1s, discards the next 0 (or interprets `01111110` as a flag).
2. **Max efficiency of slotted ALOHA?** - 36.8% (1/e).
3. **Why does a bridge not stop broadcasts?** - It operates on MAC addresses and forwards broadcast frames; only a router delimits broadcast domains.
