# Data And Computer Communication (CST372) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Multiplexing lets many signals share one link. This module covers frequency, wavelength and time division multiplexing, then spread-spectrum techniques (DSSS, FHSS) and code division multiple access.

## Multiplexing Basics
Multiplexing combines several channels onto a single higher-capacity link; a multiplexer (MUX) at the sending end and demultiplexer (DEMUX) at the receiving end implement it. The link capacity must exceed the sum of the input demands.

## Frequency Division Multiplexing (FDM)
- Each signal is modulated onto a different carrier frequency; channels are separated by guard bands.
- Analog technique; all channels are transmitted simultaneously.
- Example: AM/FM radio broadcast, first-generation analog telephone carrier systems.
- The total bandwidth is the sum of channel bandwidths plus guard bands.

## Wavelength Division Multiplexing (WDM)
- FDM applied to optical fiber: several wavelengths (colours) of light carry independent channels.
- Prisms or diffraction gratings combine and split the wavelengths.
- Dense WDM (DWDM) can carry dozens to hundreds of channels over one fiber - the backbone of long-haul networks.

## Time Division Multiplexing (TDM)
- Channels share the link by taking turns in time slots; each channel gets a periodic slot.
- **Synchronous TDM:** slots are pre-assigned, fixed frame structure. Simple, but a idle source wastes its slot. Frame rate must match the highest input rate; lower-rate sources are padded or bit-stuffed. Example: T-1 carrier (24 voice channels, 1.544 Mbps).
- **Statistical TDM:** slots are assigned to active sources on demand, with addresses in each slot. Better link utilization for bursty traffic at the cost of buffering and addressing overhead.

**Exam tip:** Given n input channels, each of rate r, compare synchronous TDM's fixed rate with statistical TDM's average rate under a stated activity factor.

## Spread Spectrum
Spread spectrum deliberately expands the signal bandwidth so it resembles noise; it gains resistance to jamming and interception, and permits multiple access.

- **DSSS (Direct Sequence):** each data bit is multiplied by a fast pseudo-random chip sequence (chipping code), spreading the spectrum. The receiver despreads with the same code. Used in 802.11b, GPS.
- **FHSS (Frequency Hopping):** the carrier hops among frequencies according to a pseudo-random sequence, one hop per dwell time. Bluetooth uses slow FHSS.
- **CDM (Code Division Multiplexing):** multiple users transmit simultaneously in the same band, separated by orthogonal codes.
- **CDMA (Code Division Multiple Access):** CDM as a multiple-access scheme; each user has a unique code, and cross-correlation between codes must be near zero. Capacity is interference-limited ("soft capacity").

**Exam tip:** Distinguish spreading (DSSS/FHSS) from sharing (CDM/CDMA): the former is about bandwidth, the latter about user separation by code.

## Quick self-check
1. What separates FDM channels? - Different carrier frequencies with guard bands.
2. Why is statistical TDM more efficient than synchronous TDM? - Slots go only to active sources, so idle channels don't waste capacity.
3. How does the receiver recover a DSSS signal? - By multiplying with the same chip sequence, despreading the wanted signal while other codes stay spread.
