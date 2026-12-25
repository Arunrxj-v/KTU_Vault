# Engineering Physics B (PHT110) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies wave physics to sound: the intensity level in decibels, the acoustics of buildings through reverberation time and the Sabine formula, and the generation, detection and applications of ultrasonic waves.

## Sound intensity level
The sound intensity level (SIL) compares an intensity I to a reference:

SIL = 10 log₁₀(I/I₀) dB,  I₀ = 10⁻¹² W/m²

Key points:

- The threshold of hearing is I₀, i.e. 0 dB; the threshold of pain is about 1 W/m², i.e. 120 dB.
- Because the scale is logarithmic, a 10 dB rise means ten times the intensity, 20 dB a hundred times.
- The ear responds roughly logarithmically to loudness, which is why the dB scale matches perception.

**Tiny example:** a source of 10⁻⁶ W/m² has SIL = 10 log₁₀(10⁶) = 60 dB.

## Reverberation and room acoustics
Reverberation is the persistence of sound in an enclosure after the source stops, due to repeated reflections. Reverberation time T is the time for the sound intensity to fall to one-millionth of its initial value (60 dB). Sabine's formula is

T = 0.161 V/A  (SI units, V in m³ and total absorption A in m² Sabine)

where A = ΣαᵢSᵢ sums each surface area times its absorption coefficient. Its significance: too long a T causes muddiness, too short makes speech weak; a value near 0.5–1 s suits speech, longer suits music.

Factors affecting the acoustics of a hall and their remedies:

- **Excessive reverberation** → use absorbing panels, curtains, carpets, upholstered seats.
- **Echoes and flutter** → shape the walls, add diffusers, avoid parallel reflecting surfaces.
- **Resonance and dead spots** → break up room geometry, place the source sensibly.
- **External noise** → sound insulation, double doors.
- **Insufficient loudness** → adequate volume (about 3–4 m³ per seat), reflectors near the stage.

**Tiny example:** a hall of volume 3000 m³ with absorption 100 m² Sabine has T = 0.161 × 3000/100 = 4.83 s. An audience adding 80 m² Sabine lowers it to 0.161 × 3000/180 = 2.68 s, a difference of about 2.15 s.

**Exam tip:** always state that T is the time for a 60 dB fall.

## Ultrasonic waves: piezoelectric generation and detection
Ultrasonics are sound waves above the audible limit (~20 kHz).

**Generation (piezoelectric oscillator):** a quartz crystal is cut to a natural frequency and placed between metal plates. An alternating voltage at resonant frequency is applied across it; the crystal alternately expands and contracts by the inverse piezoelectric effect, launching ultrasonic waves. The circuit is a valve/transistor oscillator tuned to the crystal frequency.

**Detection:** the same crystal, exposed to the arriving ultrasonic wave, develops an alternating potential across its faces by the direct piezoelectric effect; this is amplified and measured.

**Non-destructive testing:** an ultrasonic pulse is sent into a material. Discontinuities such as cracks or voids reflect part of the beam, and the echo time on the display reveals their depth (d = vt/2). It detects internal flaws in welds, castings and rails without damaging the specimen.

## Quick self-check
1. What is the threshold of hearing in dB? — 0 dB, corresponding to 10⁻¹² W/m².
2. Why does the Sabine formula use total absorption? — Reflection losses depend on area × absorption coefficient of every surface.
3. Which effect generates ultrasonic waves in a quartz crystal? — The inverse piezoelectric effect (and the direct one detects them).
