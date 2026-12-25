# Data Communication (CST285) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the physical-layer foundation of data communication: how two devices exchange data, what a signal looks like in time and frequency, which impairments limit it, and how much data a channel can carry. It then surveys guided and unguided media and the propagation modes used for wireless transmission.

## Transmission modes
- **Simplex** - one direction only (keyboard to computer, TV broadcast).
- **Half duplex** - both directions, but one at a time (walkie-talkie).
- **Full duplex** - both directions simultaneously (telephone).

**Exam tip:** be ready to classify a given real-world example into one of the three modes, and remember that half duplex shares the capacity of one channel.

## Periodic analog signals
A sine wave is described by **amplitude** (peak value), **frequency** (cycles per second, Hz) and **phase** (position relative to time zero). The period is T = 1/f.

- **Wavelength** λ = propagation speed × period = v/f; in free space λ = c/f.
- A **time-domain** plot shows amplitude against time; a **frequency-domain** plot shows amplitude against frequency.
- **Bandwidth** of a signal is the width of the frequency range it occupies (f_high − f_low), measured in Hz.
- Composite signals are sums of sine waves; Fourier analysis converts between the two domains.

**Exam tip:** distinguish signal bandwidth from channel bandwidth - a channel must be wide enough to carry the signal without distortion.

## Analog and digital data and signals
Data may be **analog** (continuous, e.g. voice) or **digital** (discrete, e.g. text as bits); signals are likewise analog or digital. This gives four combinations: analog data/analog signal, analog data/digital signal, digital data/analog signal and digital data/digital signal. A digital signal has discrete levels, a **bit rate** in bits per second, and a bit interval equal to 1/bit rate.

## Transmission impairments
- **Attenuation** - loss of signal energy with distance; measured in decibels, dB = 10 log10(P2/P1). Amplifiers or regenerators compensate.
- **Delay distortion** - different frequency components travel at different speeds, so the signal shape is smeared.
- **Noise** - thermal noise, induced noise, crosstalk and impulse noise.

The received signal must keep an adequate signal-to-noise ratio, usually quoted in dB: SNR(dB) = 10 log10(signal power / noise power).

## Data rate limits
- **Noiseless channel (Nyquist):** C = 2B log2 L bits/s, where B is bandwidth and L the number of signal levels.
- **Noisy channel (Shannon):** C = B log2(1 + SNR) bits/s, with SNR as a linear power ratio.

Tiny example: B = 3 kHz and L = 4 give 12 kbps by Nyquist; with SNR = 20 dB (= 100), Shannon gives 3000 × log2(101) ≈ 19.97 kbps. The smaller value is the practical limit.

## Guided transmission media
- **Twisted pair** - two insulated copper conductors twisted together; inexpensive, used for telephony and LANs; prone to noise and crosstalk; categories (Cat5e, Cat6) differ in supported bandwidth.
- **Coaxial cable** - central conductor surrounded by a shield; higher bandwidth and better noise immunity than twisted pair; used in cable TV and broadband.
- **Optical fiber** - a glass core carrying light; very high bandwidth, low attenuation and immunity to electromagnetic interference. It is unidirectional, so links use two fibres or duplex operation.

## Unguided media and wireless propagation
- **Radio waves** - omnidirectional, penetrate walls, low-to-mid frequencies.
- **Terrestrial microwave** - line-of-sight dish antennas at high frequencies.
- **Satellite microwave** - a microwave relay in orbit covering wide areas (GEO, MEO, LEO).
- **Infrared** - short range, cannot penetrate walls.

Wireless signals propagate as **ground waves** (following the earth's surface, low frequencies), **sky waves** (reflected by the ionosphere, HF) or **line-of-sight (LoS)** waves (VHF and above, needing a clear path).

## Quick self-check
1. What distinguishes half duplex from full duplex? Half duplex allows one direction at a time; full duplex allows both simultaneously.
2. State Shannon's capacity formula. C = B log2(1 + SNR) bits/s.
3. Which guided medium is immune to electromagnetic interference? Optical fiber.
