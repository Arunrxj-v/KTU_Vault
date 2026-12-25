# Data And Computer Communication (CST372) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers digital data communication techniques (asynchronous and synchronous transmission), error detection and correction (parity, checksum, CRC, Hamming codes), and the basic principles of circuit, packet and message switching.

## Asynchronous and Synchronous Transmission
- **Asynchronous transmission:** each character is framed by a start bit and one or more stop bits, with arbitrary gaps between characters. The receiver resynchronizes at every character. Cheap and simple (e.g. RS-232 terminals) but wastes bandwidth (typically 20% overhead for 8-bit data).
- **Synchronous transmission:** sender and receiver share a clock (separate clock line or embedded in the data), and long blocks of bits are sent with no start/stop overhead. Higher efficiency, but requires bit/character synchronization. Used in LANs and high-speed links.

**Exam tip:** Compare overhead and synchronization requirements; asynchronous re-synchronizes per character, synchronous only at block boundaries.

## Errors and Their Types
Errors arise from noise and distortion: a bit flip (single-bit error), or a burst error where several consecutive bits are corrupted. Detection adds redundancy to data; correction additionally locates the error.

## Parity Check
- **Simple parity:** append one bit so the total number of 1s is even (even parity) or odd (odd parity). Detects all odd-numbered bit errors, misses even ones (e.g. two flips).
- **Two-dimensional parity:** parity over rows and columns; detects and can correct single-bit errors and detect most bursts, at moderate overhead.

## Checksum
The data is divided into words (e.g. 16-bit), summed with end-around carry, and the one's complement of the sum is appended. The receiver re-sums and expects all 1s. Simple software implementation (IP header, UDP, TCP); weaker than CRC against structured errors.

## Cyclic Redundancy Check (CRC)
The message is treated as a polynomial and divided (modulo 2) by a generator polynomial G(x) of degree r; the r-bit remainder is appended. The receiver divides the received frame by G(x) and expects zero remainder. Detects all single-bit errors, all double-bit errors (for suitable G), any odd number of errors if G has (x+1) as a factor, and any burst shorter than r+1. Used in Ethernet, HDLC, Wi-Fi.

**Exam tip:** Be ready to perform the XOR long division for a small generator (e.g. x³+x+1) on a short message.

## Forward Error Correction (FEC) and Hamming Code
- **FEC** adds enough redundancy that the receiver can correct errors without retransmission - essential for one-way or high-latency links (satellites, storage).
- **Hamming distance** d = number of bit positions in which two codewords differ. To detect e errors, need d ≥ e+1; to correct t errors, d ≥ 2t+1.
- **Hamming code:** r parity bits placed at power-of-two positions cover data bits position by position (even parity over positions whose binary index has that bit set). The syndrome identifies the error position; a (7,4) code corrects single errors.

## Basic Principles of Switching
- **Circuit switching:** a dedicated path is reserved for the whole session (classic telephone). Constant delay after setup, but wasteful for bursty traffic.
- **Packet switching:** data is split into packets that are routed independently (datagram) or along a path (virtual circuit). Efficient sharing, but variable delay and possible loss/reordering.
- **Message switching:** entire messages are stored and forwarded node by node; large messages block links (store-and-forward).

**Exam tip:** Relate each switching principle to an application and to a delay/utilisation trade-off.

## Quick self-check
1. Can simple parity detect two flipped bits? - No, even parity is preserved.
2. What generator factor guarantees detection of all odd-number errors? - The factor (x + 1).
3. Minimum Hamming distance to correct 2 errors? - 5 (2t + 1).
