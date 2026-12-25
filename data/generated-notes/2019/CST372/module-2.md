# Data And Computer Communication (CST372) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the physical channels that carry signals. It contrasts guided media (wires and fibers) with unguided media (radio, microwave, infrared), then looks at how wireless signals propagate through the environment.

## Guided Transmission Media
Guided media confine the signal to a physical path.

- **Twisted pair:** two insulated copper conductors twisted together to reduce crosstalk and interference. Cheap and widely installed; used in telephone access networks and LANs. Cat 5e/6 supports 100 Mbps-10 Gbps over short runs. Vulnerable to attenuation and EMI; shielding (STP) helps.
- **Coaxial cable:** a central conductor surrounded by insulation, a braided shield and an outer jacket. Higher bandwidth and better noise immunity than twisted pair; used for cable TV and broadband. Thick (10Base5) and thin (10Base2) Ethernet variants are classic examples.
- **Optical fiber:** carries light through a glass core with cladding. Enormous bandwidth, very low attenuation and immunity to electromagnetic interference; used for backbone and long-haul links. Multimode (LED, short distances) versus single mode (laser, long distances) is the main distinction.

**Exam tip:** Be able to rank the three guided media by bandwidth, cost, and noise immunity, and justify each ranking with one property (twisting, shielding, light-based transmission).

## Unguided Media
Unguided media transmit through free space and are usually described by frequency band.

- **Radio waves:** roughly 3 kHz-1 GHz; omnidirectional, penetrate buildings, used for AM/FM radio, TV, and paging.
- **Terrestrial microwave:** 1-300 GHz, dish antennas aligned line of sight, used for long-distance trunk links. Requires repeaters and careful alignment.
- **Satellite microwave:** a microwave link with a satellite as repeater. GEO (~36,000 km) vs MEO vs LEO orbit trade coverage against latency. Used for broadcast, telephony backhaul and GPS.
- **Infrared:** very high frequency, short range, cannot pass walls; used in remote controls and short indoor links.

**Exam tip:** Compare terrestrial and satellite microwave on distance, latency and cost.

## Wireless Propagation
Three mechanisms explain how radio energy travels from transmitter to receiver.

- **Ground wave propagation:** follows the curvature of the earth along the ground; used by low-frequency signals (AM radio) over long distances.
- **Sky wave propagation:** signal reflects off the ionosphere and returns to earth; used by HF (shortwave) radio, supporting long-range communication and varying with time of day.
- **Line-of-Sight (LoS) propagation:** transmitter and receiver must be within sight; the dominant mode for VHF/UHF/microwave and satellite links. LoS is limited by curvature of the earth, obstacles, and atmospheric refraction.

**Exam tip:** LoS distance is often approximated as d ≈ 3.57√(h) km where h is antenna height in metres (both antennas raised doubles the reach). State the assumptions.

## Quick self-check
1. Why is twisted pair twisted? - To cancel crosstalk and interference by swapping conductor positions.
2. Which medium is immune to EMI and why? - Optical fiber, because it carries light, not electrical current.
3. Which propagation mode supports shortwave radio at night? - Sky wave, via ionospheric reflection.
