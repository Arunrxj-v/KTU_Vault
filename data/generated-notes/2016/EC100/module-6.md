# Basics Of Electronics Engineering (EC100) - Module 6

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The final module covers optical communication - the system block diagram, light transmission through fiber, and its advantages - and entertainment electronics: cable TV, CCTV and DTH systems. It rounds off the course by showing how communication principles apply to modern high-bandwidth and consumer systems.

## Optical communication system
Optical fiber carries information as light pulses.

- Block diagram: transmitter (source of information → driver → LED/laser) → optical fiber → repeater/amplifier (optional) → receiver (photodetector → amplifier → signal processing → output).
- Wavelength regions: ≈ 850 nm, 1300 nm and 1550 nm (the last has the lowest attenuation, ≈ 0.2 dB/km).
- Modulation: intensity modulation of the light source (on/off keying is common).
- Components: core, cladding, buffer/strength members.

**Exam tip:** Draw and label the block diagram - transmitter, fiber, receiver - and mention the light source and detector by name (LED/laser; photodiode).

## Light transmission through fiber
Fiber guides light by total internal reflection.

- Structure: a core (higher refractive index n1) surrounded by cladding (lower index n2).
- Principle: if the ray strikes the core-cladding boundary at an angle greater than the critical angle, it is totally internally reflected and stays inside the core.
- Critical angle: `θc = sin⁻¹(n2/n1)`; numerical aperture: `NA = √(n1² - n2²)`.
- Types: multimode step-index, multimode graded-index, single-mode (very small core, long distance).
- Loss mechanisms: absorption, scattering (Rayleigh), bending loss, connector loss.

**Exam tip:** Explain total internal reflection with a diagram and state the condition for it (angle > critical angle) - the most expected answer.

## Advantages of optical communication
Fiber outperforms copper in several ways.

- Very high bandwidth - huge data rates over a single fiber.
- Low attenuation - long repeater spacing.
- Immunity to electromagnetic interference and no crosstalk.
- Electrical isolation, no ground loops, high security (difficult to tap).
- Light weight and small size, abundant raw material (silica).
- Drawbacks: fragile fiber, precise splicing needed, cost of transceivers.

**Exam tip:** List 5-6 advantages with one-phrase justification each - a quick, high-scoring part.

## Entertainment electronics: cable TV, CCTV, DTH
Consumer distribution systems built on the same principles.

- Cable TV: head-end (satellite antennas, receivers, modulators) → coaxial/fiber distribution network → amplifiers → subscriber. Multiple channels are frequency-division multiplexed on one cable; set-top boxes decode.
- CCTV: closed circuit camera → cable/IP network → monitor/recorder. Used for surveillance: cameras, DVR/NVR, displays. Block diagram is simple: camera → transmission → monitor.
- DTH (Direct-to-Home): satellite broadcasts signals → dish antenna with LNB (low-noise block downconverter) → satellite receiver (set-top box) → TV. Digital compression allows many channels.

**Exam tip:** Keep the block diagrams simple and labeled; explain that cable TV is a shared wired distribution while DTH is a satellite broadcast to an individual dish.

## Quick self-check
1. What phenomenon guides light inside an optical fiber? - Total internal reflection at the core-cladding boundary.
2. Name two advantages of optical fiber over copper cable. - Very high bandwidth and immunity to electromagnetic interference.
3. What does the LNB in a DTH system do? - Converts the received satellite signal down to a lower frequency for the receiver.
