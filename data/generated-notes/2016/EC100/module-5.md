# Basics Of Electronics Engineering (EC100) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys communication systems: the principles of AM and FM modulation, frequency bands, the superheterodyne receiver, geo-stationary satellite systems, and the basics of cellular mobile communication including cells and frequency reuse. It shows how information (audio, video, data) is impressed on a carrier and recovered at the receiver.

## Radio communication: AM and FM
Modulation varies a carrier wave in step with the message signal.

- Why modulate: efficient radiation with practical antennas, multiplexing, and reduced noise sensitivity of the band.
- AM (Amplitude Modulation): carrier amplitude varies with the message; `m(t) = (Ac + Am·sin ωm t)sin ωc t`. Bandwidth = 2 × message bandwidth. Modulation index `m = Am/Ac` (0 to 1). Simple receiver but noise-prone.
- FM (Frequency Modulation): carrier frequency deviates with the message; constant amplitude, better noise immunity, wider bandwidth (Carson's rule: `BW ≈ 2(Δf + fm)`).
- AM is used for broadcast radio (medium/short wave); FM for high-quality VHF broadcast and mobile applications.

**Exam tip:** Compare AM and FM on bandwidth, noise immunity and circuit complexity - a standard comparison question.

## Frequency bands
The electromagnetic spectrum is divided into bands by frequency.

- VLF/LF/MF (up to 3 MHz): navigation, AM broadcast (≈ 531-1602 kHz).
- HF (3-30 MHz): short-wave radio, amateur.
- VHF (30-300 MHz): FM radio (88-108 MHz), TV, mobile.
- UHF (300 MHz-3 GHz): TV, cellular, Wi-Fi, satellites.
- SHF/microwave and above: radar, satellite links, optical (infrared at the high end).
- General rule: higher frequency → wider bandwidth → more data, but shorter range and line-of-sight behaviour.

**Exam tip:** Memorize the AM and FM broadcast ranges and the general VHF/UHF distinction. Tie band choice to bandwidth need.

## Superheterodyne receiver
The dominant receiver architecture: mix incoming RF to a fixed intermediate frequency (IF).

- Blocks: antenna → RF amplifier → mixer (with local oscillator) → IF amplifier → detector → audio amplifier → speaker.
- The mixer produces sum and difference frequencies; the IF filter selects the difference (fixed IF, e.g. 455 kHz for AM, 10.7 MHz for FM).
- Advantage: all amplification and selectivity happen at one fixed IF, regardless of the received station frequency; tuning changes only the local oscillator (tracked with the RF stage).
- Image frequency interference is the main drawback; the RF stage and image-reject filter suppress it.

**Exam tip:** Draw the block diagram and explain why IF amplification is the key advantage - a guaranteed exam item.

## Satellite and mobile communication
Satellite systems relay signals over long distances; cellular systems serve many users with limited spectrum.

- Geo-stationary satellite: orbits at ≈ 35 786 km above the equator with a 24-hour period, so it appears fixed relative to the earth; three satellites cover most of the globe. Used for broadcast, telephony and navigation links. Advantages: constant antenna pointing, wide coverage.
- Cellular communication: the service area is divided into small cells, each served by a base station (cell tower). Frequencies are reused in cells sufficiently far apart (frequency reuse) to increase capacity. Handoff transfers a call between cells as the user moves. Concepts: cell size, cluster, reuse factor, co-channel interference.

**Exam tip:** Explain why geo-stationary satellites need an equatorial orbit, and draw a frequency-reuse diagram with distinct channel sets - both are classic questions.

## Quick self-check
1. What is the bandwidth of an AM signal with a 5 kHz message? - 10 kHz.
2. Why does a superheterodyne receiver use a fixed IF? - All stations are converted to the same frequency, so one set of tuned amplifiers gives constant selectivity and gain.
3. Why is frequency reuse important in cellular networks? - It increases system capacity by allowing the same frequencies in distant cells.
