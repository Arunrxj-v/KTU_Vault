# Data Communication (CST285) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Multiplexing lets many users share one physical link, while spread spectrum spreads a signal over a wide band for robustness and multiple access. This module covers the three classic multiplexing families and their TDM variants, then the spread-spectrum schemes and CDMA.

## Multiplexing
Multiplexing combines several channels onto one link; a multiplexer (MUX) at the sender and demultiplexer (DEMUX) at the receiver do the work.

- **FDM (Frequency Division Multiplexing)** - each channel gets its own frequency band, separated by guard bands. Analog signals; the link bandwidth must exceed the sum of channel bandwidths.
- **WDM (Wavelength Division Multiplexing)** - FDM applied to optical fiber, where channels are distinguished by wavelength (colour) of light; a prism or grating combines and splits them.
- **TDM (Time Division Multiplexing)** - channels share the link in time slots. It is used for digital data and needs synchronization.

**Characteristics:** FDM is analog-friendly and continuous; TDM is digital-friendly and bursty traffic wastes slots unless statistical TDM is used.

## TDM variants
- **Synchronous TDM:** every channel gets a fixed slot in each frame, whether or not it has data. The frame rate must match the samplings; bit stuffing handles differing input rates.
- **Statistical TDM (statistical multiplexing):** slots are assigned only to active channels on demand, with addresses/tags identifying them. It improves efficiency for bursty traffic but needs buffers and may lose or delay data under overload.

Tiny example: 4 inputs of 1 Mbps each into a 4 Mbps link fit exactly in synchronous TDM once framing overhead is ignored; statistical TDM could admit more sources because average load is lower.

**Exam tip:** be prepared to compute the frame rate, frame duration and link rate of a synchronous TDM system given input rates and slot sizes.

## Spread spectrum
Spread spectrum widens a narrowband signal over a much larger bandwidth, making it resistant to interference and hard to intercept.

- **DSSS (Direct Sequence Spread Spectrum):** each bit is multiplied by a fast pseudo-random chip sequence (Barker or PN code). The processing gain is the ratio of chip rate to bit rate; a receiver correlating with the same code recovers the data.
- **FHSS (Frequency Hopping Spread Spectrum):** the carrier hops among frequencies according to a PN sequence, either fast (several hops per bit) or slow (several bits per hop).
- **CDM (Code Division Multiplexing):** several signals share one band simultaneously, each with a distinct orthogonal code, so a receiver separates them by correlation.

## CDMA
**CDMA (Code Division Multiple Access)** is CDM used as a multiple-access scheme. Each station is assigned a unique chip code; stations are orthogonal when their codes have zero cross-correlation. On reception you multiply by a station's code and integrate: the wanted station's data adds coherently while others average toward zero.

Tiny example: with two users whose codes are +1 −1 +1 −1 and +1 +1 −1 −1, the sum transmitted is a composite; multiplying by the first code and averaging recovers the first user's bit.

**Exam tip:** CDMA needs no guard bands or time slots - capacity is limited by noise and code cross-correlation, not by orthogonal slicing.

## Quick self-check
1. Which multiplexing technique suits optical fiber? WDM.
2. How does statistical TDM differ from synchronous TDM? Slots are assigned on demand to active channels instead of fixed per channel.
3. What is the role of the chip sequence in DSSS? It spreads each bit over a wide band; the receiver correlates with the same sequence to despread.
