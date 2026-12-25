# Basics Of Electrical & Electronics Engineering (EST130) - Module 6

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces communication systems from telegraphy to 5G. It covers AM and FM, frequency bands, the superheterodyne receiver, antenna principles, cellular communication and GSM.

## Evolution of Communication Systems
Telegraphy (wired, coded messages) → telephony → radio → television → digital communication → mobile networks (1G analogue, 2G GSM, 3G, 4G LTE, 5G). Each generation increased capacity, data rate and service variety.

## AM and FM
- **Amplitude modulation (AM):** the carrier amplitude varies with the message: v = (Vc + Vm sin ωm t) sin ωc t. Bandwidth = 2fm. Modulation index m = Vm/Vc. AM is simple but susceptible to noise.
- **Frequency modulation (FM):** the carrier frequency varies with the message; bandwidth ≈ 2(Δf + fm) (Carson's rule). FM has better noise immunity but needs more bandwidth.
- **Frequency bands:** VLF, LF, MF (AM broadcast ~530-1600 kHz), HF, VHF (FM broadcast 88-108 MHz), UHF, SHF, EHF; mobile services use UHF/SHF (e.g. 900/1800 MHz for GSM).

## Superheterodyne Receiver
Block diagram: antenna → RF amplifier → mixer (with local oscillator) → IF amplifier and filter → detector/demodulator → audio/video amplifier → output. The mixer converts every received station to a fixed intermediate frequency (IF), where selective filtering and stable amplification are easy - hence excellent selectivity and sensitivity. In AM receivers IF is typically 455 kHz.

**Exam tip:** the key idea is "frequency translation to a fixed IF"; the local oscillator frequency fLO = fs ± fIF.

## Antenna Principle
An antenna converts a guided wave into a radiating electromagnetic wave and vice versa.

- Radiation comes from accelerated charges - an alternating current in a conductor produces time-varying fields that detach and propagate.
- A dipole of length λ/2 is resonant and radiates efficiently.
- Parameters: gain, directivity, radiation resistance, bandwidth, polarisation.
- The antenna is reciprocal: the same structure works for transmit and receive.

## Cellular Communication
The service area is divided into cells, each served by a base station. Frequencies are reused in non-adjacent cells (frequency reuse), and handover transfers a call as the user moves. Cell sizes vary (macro, micro, pico), and the network includes a mobile station, base station subsystem and core network. Advantages: reuse of spectrum, increased capacity, lower transmitter power and better coverage.

## GSM
GSM (Global System for Mobile Communications) is a digital cellular standard using TDMA and FDMA. Block diagram: mobile station (MS) → base transceiver station (BTS) → base station controller (BSC) → mobile switching centre (MSC) → PSTN/PDN, with authentication (SIM), HLR/VLR databases and protocols for call setup, mobility and handover. GSM uses 900/1800 MHz bands in India, with encrypted digital voice and SMS services.

## Quick self-check
1. What is the bandwidth of an AM signal with 5 kHz modulating frequency? → 10 kHz.
2. Why is the IF fixed in a superheterodyne receiver? → It allows sharp, selective filters and stable high-gain amplification regardless of the received station.
3. How does an antenna radiate? → From accelerated charges in the conductor, producing time-varying fields that propagate as EM waves.
