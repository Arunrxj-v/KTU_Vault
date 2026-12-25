# Data Communication (CST285) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from raw transmission to reliable and flexible delivery: how receivers stay aligned with the bit stream, how errors are detected and corrected, and how networks switch traffic between endpoints. It closes the course with the core techniques used by real data links.

## Asynchronous and synchronous transmission
- **Asynchronous transmission** sends data in short frames (start bit, data bits, optional parity, stop bit) and resynchronizes at the start of every character. Cheap and simple, but with overhead per character; suitable when data is generated intermittently (keyboard).
- **Synchronous transmission** sends long blocks of data with a common clock (or clock encoding) and a preamble/sync pattern. Far less overhead and higher throughput, but the receiver must stay synchronized over the whole block; padding may be needed.

**Exam tip:** asynchronous means "not sharing a clock", not "slow" - the receiver still samples each bit using the start-bit transition.

## Errors and detection
Transmission errors flip bits (**single-bit**), or damage a run (**burst error**) because of noise, attenuation or crosstalk.

- **Parity check** - adds one bit so the number of 1s is even (even parity) or odd. Detects all odd-numbered bit errors, misses even ones.
- **Checksum** - the sender sums data words in one's complement, complements the sum and sends it; the receiver repeats the sum and compares. Simple, but weaker than CRC.
- **CRC (Cyclic Redundancy Check)** - treat the bit string as a polynomial, divide (XOR) by a generator G, append the remainder. The receiver divides again; a non-zero remainder means an error. Detects all single, double and odd-numbered errors, and all bursts shorter than the generator degree.
- **FEC (Forward Error Correction)** - adds redundancy so the receiver can correct errors without retransmission; essential for one-way links and high-latency channels.

**Hamming distance** is the number of bits in which two valid codewords differ. To detect d errors you need distance d + 1; to correct t errors you need distance 2t + 1.

## Hamming code
Place parity bits at positions that are powers of two (1, 2, 4, 8 ...), data elsewhere. Each parity bit checks the positions whose index has that bit set. At the receiver, recomputing the parity bits gives a syndrome; the binary value of the syndrome is the position of the erroneous bit, which is then flipped.

Tiny example: with 4 data bits and 3 parity bits (7-bit code), a single error at position 5 gives syndrome 101 = 5.

**Exam tip:** Hamming codes are SEC (single-error correcting); adding an overall parity bit extends them to SEC-DED.

## Basic principles of switching
Switching connects end devices through intermediate nodes rather than a full mesh.

- **Circuit switching** - a dedicated path is reserved for the whole call (telephone network). Fixed delay, no sharing during the call, wasteful for bursty data.
- **Packet switching** - data split into packets, each carrying a header, routed independently and shared (datagram) or along established paths (virtual circuit). Efficient for bursty traffic, but variable delay and possible loss/reordering.
- **Message switching** - whole messages are stored and forwarded hop by hop. High delay and storage demands; largely historical.

**Exam tip:** compare circuit vs packet switching on setup delay, resource utilization, delay variability and suitability for voice vs data.

## Quick self-check
1. Which error-detection method detects all burst errors shorter than its generator polynomial? CRC.
2. What minimum Hamming distance corrects two errors? 5 (since 2t + 1 = 5).
3. Why is packet switching better for bursty traffic? It shares link capacity statistically instead of reserving it for a whole call.
