# Introduction to Electrical Engineering (BE101) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Continuing AC analysis, this module deals with complex power and power factor, then with resonance in series and parallel circuits: the conditions for resonance, energy exchange, bandwidth and quality factor, and how impedance and admittance vary with frequency around resonance.

## Complex Power and Power Factor
- Instantaneous power in AC has a double-frequency component; the useful averages are:
  - **Active power:** $P = V_{rms}I_{rms}\cos\phi$ (watts) - the power actually converted.
  - **Reactive power:** $Q = V_{rms}I_{rms}\sin\phi$ (volt-amperes reactive) - power oscillating between source and reactive elements.
  - **Apparent power:** $S = V_{rms}I_{rms}$ (VA).
- **Complex power:** $\mathbf{S} = \mathbf{V}\mathbf{I}^* = P + jQ$.
- **Power factor:** $\cos\phi = P/S$, where $\phi$ is the angle between voltage and current. A lagging power factor means an inductive load, a leading one a capacitive load.
- Power triangle: $S^2 = P^2 + Q^2$.

## Resonance in Series Circuits
- A series RLC circuit resonates when $X_L = X_C$, i.e. $\omega_0 L = 1/(\omega_0 C)$, giving
$$\omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}}.$$
- At resonance $Z = R$ (minimum), current is maximum, and voltage and current are in phase ($\phi = 0$, unit power factor).
- The voltages across L and C are equal and opposite, each possibly much larger than the supply voltage - voltage magnification.
- Bandwidth: $\Delta f = f_2 - f_1 = f_0/Q$, where the half-power frequencies satisfy $|Z| = \sqrt{2}R$.

## Resonance in Parallel Circuits
- A practical parallel circuit (coil in parallel with capacitor) resonates when the susceptances cancel; the impedance is maximum, and the line current is minimum.
- Ideal parallel LC resonance is an anti-resonance: impedance theoretically infinite, circulating current between L and C.

## Energy, Bandwidth and Quality Factor
- At resonance the magnetic energy in L and the electric energy in C oscillate in exchange while the source supplies only the losses in R.
- **Quality factor:** $Q = \omega_0 L/R = 1/(\omega_0 CR) = \frac{1}{R}\sqrt{\frac{L}{C}} = \frac{f_0}{\Delta f}$.
- High $Q$ means a sharp resonance (narrow bandwidth); low $Q$ means a broad response.

## Variation of Impedance and Admittance with Frequency
- Series RLC: $|Z|$ falls to $R$ at $f_0$ then rises; below $f_0$ the circuit is capacitive, above it inductive.
- Parallel circuit: $|Z|$ peaks at resonance; admittance is minimum there.
- The resonance curves (current versus frequency) for various $R$ illustrate the trade-off between selectivity and damping.

**Exam tip:** Remember the three resonance formulas $f_0 = 1/(2\pi\sqrt{LC})$, $Q = f_0/\Delta f$ and $Q = \frac{1}{R}\sqrt{L/C}$; numerical problems usually combine them.

## Quick self-check
1. A series RLC circuit has $L = 1$ mH and $C = 1\,\mu$F. Find $f_0$. - $f_0 = 1/(2\pi\sqrt{10^{-9}}) \approx 5.03$ kHz.
2. At resonance, what is the power factor of a series RLC circuit? - Unity ($\phi = 0$).
3. If $Q = 50$ and $f_0 = 5$ kHz, what is the bandwidth? - $\Delta f = f_0/Q = 100$ Hz.
