# Data Communication (CST285) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is about converting one form of information into another: digital data into digital signals, analog data into digital signals, digital data into analog signals, and analog data into analog signals. Each conversion has a standard family of schemes, and each scheme trades bandwidth, DC components, synchronization and noise immunity differently.

## Digital data to digital signal
Line coding maps a bit stream onto voltage levels.

- **NRZ (Non-Return-to-Zero)** - the level stays constant for the whole bit interval. NRZ-L uses a level per bit; NRZ-I inverts on a 1. Simple, but lacks synchronization and may have a DC component.
- **RZ (Return-to-Zero)** - the level returns to zero in the middle of each bit; a transition gives clocking, but it needs more bandwidth.
- **Multilevel binary** - more than two levels, so each symbol carries several bits (e.g. bipolar-AMI, where 0 is zero and 1s alternate in polarity).
- **Biphase** - Manchester and differential Manchester encode a transition within each bit; self-clocking, at the cost of higher bandwidth.

**Exam tip:** Manchester encoding is self-synchronizing and has no DC component - a favourite comparison question against NRZ.

## Analog data to digital signal
- **Sampling theorem:** a signal band-limited to f_max can be reconstructed exactly if sampled at least 2f_max times per second.
- **PCM (Pulse Code Modulation):** sample → quantize → encode. The PCM bit rate is n × f_s, where n = log2 L is bits per sample and f_s the sampling rate. Example: voice at 4 kHz sampled 8000 times/s with 8 bits gives 64 kbps.
- **Delta Modulation (DM):** records only whether the signal rose or fell since the last sample, at 1 bit per sample. Simpler than PCM but subject to slope overload and granular noise.

**Exam tip:** quantization error decreases by roughly 6 dB per additional bit - a common numerical question.

## Digital data to analog signal
These techniques modulate a carrier for transmission over analog media.

- **ASK (Amplitude Shift Keying)** - carrier amplitude switched between levels; simple but weak against noise.
- **FSK (Frequency Shift Keying)** - two (or more) frequencies represent bits; robust, used in modems.
- **PSK (Phase Shift Keying)** - the carrier phase changes; BPSK uses 0° and 180°, QPSK four phases, each symbol carrying 2 bits.

Bandwidth for ASK/PSK is roughly (1 + d)B, and for FSK roughly (1 + d)B + 2Δf, where B is the signal bit rate and d depends on modulation.

## Analog data to analog signal
Modulation shifts a baseband signal to a carrier frequency.

- **AM (Amplitude Modulation)** - the carrier amplitude varies with the modulating signal; bandwidth is 2 × the modulating signal bandwidth.
- **FM (Frequency Modulation)** - the carrier frequency varies with the signal; wider bandwidth, better noise immunity.
- **PM (Phase Modulation)** - the carrier phase varies with the signal.

**Exam tip:** FM trades bandwidth for noise immunity, which is why it sounds cleaner than AM.

## Quick self-check
1. What is the minimum sampling rate for a 4 kHz band-limited signal? 8 kHz.
2. Which line code is self-clocking and has no DC component? Manchester (biphase).
3. How many bits per symbol does QPSK carry? Two.
