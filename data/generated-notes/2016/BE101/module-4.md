# Introduction to Electrical Engineering (BE101) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces alternating current: how sinusoidal voltages are generated, how waveforms are characterised by RMS and average values, and how phasors turn sinusoidal steady-state circuits into algebraic problems. It then applies phasor analysis to RL, RC and RLC circuits using complex impedance and admittance.

## Generation and Description of AC
- A coil rotating in a magnetic field produces $e = E_m\sin\omega t$ (Faraday's law); one revolution corresponds to one cycle.
- **Frequency** $f$ (Hz), **period** $T = 1/f$ (s), **angular frequency** $\omega = 2\pi f$.
- India's supply standard is 230 V RMS, 50 Hz.

## RMS, Average, Peak Factor and Form Factor
For a periodic waveform $v(t)$:
- **Average value:** $V_{av} = \frac{1}{T}\int_0^T v(t)\,dt$ (zero over a full sine cycle, so half-cycle average $2V_m/\pi$ is used).
- **RMS value:** $V_{rms} = \sqrt{\frac{1}{T}\int_0^T v^2(t)\,dt}$ - the equivalent dc value for heating power.
- For a pure sinusoid: $V_{rms} = V_m/\sqrt{2}$, $V_{av} = 2V_m/\pi$.
- **Peak factor** $= V_m/V_{rms}$ ($\sqrt{2}$ for sine); **form factor** $= V_{rms}/V_{av}$ ($\pi/(2\sqrt{2}) \approx 1.11$ for sine).
- Composite waveforms are handled term by term: for $v = v_1 + v_2 + \cdots$, $V_{rms} = \sqrt{V_{1rms}^2 + V_{2rms}^2 + \cdots}$ when the components are orthogonal (different harmonics).

## Phasor Concepts and Complex Representation
- A sinusoid $v(t) = V_m\cos(\omega t + \phi)$ is represented by the phasor $\mathbf{V} = V_m\angle\phi$ (amplitude) or $V_{rms}\angle\phi$ (RMS phasor).
- Forms: rectangular $a + jb$, polar $r\angle\theta$, exponential $re^{j\theta}$, with $r = \sqrt{a^2+b^2}$, $\theta = \tan^{-1}(b/a)$.
- **Phasor diagram:** vectors drawn in the complex plane showing magnitude and relative phase (e.g. current lags voltage in an inductor by 90°).
- Differentiation becomes multiplication by $j\omega$: a derivative leads by 90°.

## Impedance and Admittance
- Impedance $\mathbf{Z} = \mathbf{V}/\mathbf{I} = R + jX$ (ohms); admittance $\mathbf{Y} = 1/\mathbf{Z} = G + jB$ (siemens).
- Resistor: $Z_R = R$; inductor: $Z_L = j\omega L$; capacitor: $Z_C = 1/(j\omega C) = -j/(\omega C)$.
- Series impedances add; parallel admittances add: $\mathbf{Y}_{eq} = \sum \mathbf{Y}_k$.

## Phasor Analysis of RL, RC and RLC
- **RL series:** $Z = R + j\omega L$, $|Z| = \sqrt{R^2 + (\omega L)^2}$, current lags voltage by $\phi = \tan^{-1}(\omega L/R)$.
- **RC series:** $Z = R - j/(\omega C)$, current leads voltage by $\phi = \tan^{-1}(1/\omega RC)$.
- **RLC series:** $Z = R + j(\omega L - 1/\omega C)$; the circuit is inductive below resonance, capacitive above it.
- Procedure: draw the circuit, convert to phasors, compute $\mathbf{I} = \mathbf{V}/\mathbf{Z}$, then convert back to time domain if required.

**Exam tip:** For series circuits use one current phasor as reference; for parallel circuits use the voltage phasor as reference. Label every phasor diagram with angle arrows - examiners award marks for the diagram.

## Quick self-check
1. What is the RMS value of $v = 325\sin(100\pi t)$ V? - $V_{rms} = 325/\sqrt{2} \approx 230$ V; $f = 50$ Hz.
2. What is the impedance of a $10\,\Omega$ resistor in series with a $50\,\text{mH}$ inductor at 50 Hz? - $Z = 10 + j15.7\,\Omega$, $|Z| \approx 18.6\,\Omega$.
3. Does current lead or lag in a capacitive circuit? - It leads the voltage.
