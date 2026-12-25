# BASIC CONCEPTS IN COMPUTER NETWORKS (PBCCT304) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module moves from physical bit transmission to reliable transfer over a single link. It covers media, signal strength and interference, encoding and multiplexing, then flow control and ARQ, HDLC, IEEE 802 LANs and wireless LANs.

## Physical Layer Design Issues: Media, Signal Strength and Interference
- Guided media: twisted pair, coaxial cable, optical fibre (highest bandwidth, immune to EMI). Unguided: radio, microwave, infrared.
- Signal strength attenuates with distance; attenuation, distortion and noise lower the signal-to-noise ratio (SNR).
- Interference (crosstalk, EMI, multipath) corrupts signals; Shannon's capacity C = B log2(1 + SNR) gives the maximum bit rate over a noisy channel.
- Design goals: adequate bandwidth, low error rate, correct synchronization.

**Exam tip:** Nyquist (noiseless) versus Shannon (noisy) capacity formulas are frequently asked - know when each applies.

## Data Encoding
- Digital-to-digital: NRZ (baseline wander), Manchester (self-clocking, used by classic Ethernet), differential Manchester (802.5 token ring).
- Analog-to-digital: PCM = sampling at the Nyquist rate, quantization, encoding - used for digitized voice.
- Digital-to-analog: ASK, FSK, PSK and QAM (combined amplitude and phase).
- Encoding must let the receiver extract a clock and detect errors.


**Exam tip:** Sketch waveforms for a bit pattern in NRZ-L, NRZ-I and Manchester.

## Multiplexing (TDM, FDM)
- FDM: channels share the medium as frequency bands (radio, cable TV); guard bands prevent overlap.
- TDM: users share time slots on a link round-robin; synchronous TDM wastes slots when a source is idle, statistical TDM improves efficiency.
- WDM is essentially FDM applied to optical fibre.

**Exam tip:** Compare FDM and TDM in a table: sharing dimension, guard space and efficiency.

## Data Link Layer Design Issues: Flow Control and ARQ
- Core duties: framing (byte/bit stuffing), error detection (parity, checksum, CRC), error control and flow control.
- Stop-and-wait: the sender waits for an ACK per frame; efficiency ≈ 1/(1 + 2a), where a = propagation delay / transmission time.
- Sliding window: several frames may be outstanding; Go-Back-N retransmits from the lost frame, Selective Repeat retransmits only the lost one.
- ARQ (Automatic Repeat reQuest) combines error detection, ACK/NAK and retransmission; with k-bit sequence numbers, window ≤ 2^k − 1 for GBN and ≤ 2^(k−1) for SR.

**Exam tip:** Stop-and-wait and GBN efficiency numericals are very common.

## Data Link Protocols: HDLC
- High-level Data Link Control: bit-oriented ISO standard protocol.
- Frame: flag 01111110 | address | control | information | FCS | flag; bit stuffing after five consecutive 1s.
- Three frame types: I-frames (data), S-frames (supervisory: RR, RNR, REJ), U-frames (unnumbered, link management).
- Supports normal response mode (NRM) and asynchronous balanced mode (ABM); connection-oriented or connectionless (UI frames).

**Exam tip:** Draw the HDLC frame and label each field; bit stuffing is a standard 2-mark question.

## IEEE 802 for LANs: 802.3 and 802.5
- IEEE 802 splits the data link layer into LLC (802.2) and MAC.
- 802.3 (Ethernet): CSMA/CD - carrier sense, multiple access, collision detection. Frame: preamble, SFD, destination, source, length/type, data, FCS. Minimum frame 64 bytes; binary exponential backoff on collision.
- 802.5 (Token Ring): a token circulates and only its holder transmits - no collisions, deterministic access, but token-management overhead.

**Exam tip:** Explain CSMA/CD step by step and why the 64-byte minimum frame is needed for reliable collision detection.

## Wireless LANs: 802.11
- Architecture: BSS with an access point, ESS extension, and ad-hoc IBSS.
- Uses CSMA/CA instead of CSMA/CD: collisions cannot be detected reliably over radio (hidden-node problem), so RTS/CTS exchanges and MAC-level ACKs are used.
- DIFS/SIFS interframe spacing and random backoff coordinate access; physical variants (802.11a/b/g/n/ac/ax) differ in band and modulation.

**Exam tip:** Compare 802.3 CSMA/CD with 802.11 CSMA/CA and explain why collision detection is impossible over radio.

## Quick self-check
1. Which encoding is self-clocking and used in classic Ethernet? - Manchester.
2. What window size does Go-Back-N allow with 3-bit sequence numbers? - Up to 7 (2^3 − 1).
3. Why does 802.11 use CSMA/CA? - Radio stations cannot reliably detect collisions, so they avoid them with backoff, RTS/CTS and ACKs.
