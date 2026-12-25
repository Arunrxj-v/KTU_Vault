# Analog Circuits (PCECT303) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies negative feedback and its use in oscillators. It covers the general feedback structure, the four topologies and their impedance effects, then the Wien-bridge, Hartley and crystal oscillators with the Barkhausen criterion.

## Feedback: structure and effects
The general feedback structure has a forward amplifier A and a feedback network β, with closed-loop gain Af = A/(1 + Aβ). The loop gain is Aβ and the desensitivity factor is (1 + Aβ). Negative feedback desensitises gain to A variations, extends bandwidth by (1 + Aβ), reduces nonlinear distortion and noise contributed by the forward path, and changes input and output impedances depending on how the feedback is mixed and sampled.

**Exam tip:** The gain-bandwidth product is approximately constant with feedback, so reducing gain by (1 + Aβ) widens bandwidth by the same factor.

## The four feedback topologies
Input mixing is series (voltage) or shunt (current); output sampling is voltage (parallel) or current (series).

- Voltage-series (series-shunt): samples output voltage, mixes input voltage; Rin increases, Rout decreases.
- Voltage-shunt (shunt-shunt): samples voltage, mixes current; both Rin and Rout decrease.
- Current-series (series-series): samples current, mixes voltage; both Rin and Rout increase.
- Current-shunt (shunt-series): samples current, mixes current; Rin decreases, Rout increases.

Analysis of a discrete BJT circuit in voltage-series feedback starts by identifying the feedback network (often a resistor from collector to emitter/base), calculating β as the fraction of output returned, then using Af ≈ 1/β when Aβ ≫ 1, and finally computing input and output resistances with the (1 + Aβ) factors. Voltage-shunt analysis is similar, but β has units of conductance and the closed-loop gain is a transresistance.

**Exam tip:** Classify the topology from the input connection and the sampled output quantity before doing any algebra.

## Oscillators
Oscillators are classified as RC (Wien bridge, phase shift), LC (Hartley, Colpitts) and crystal. The Barkhausen criterion requires loop-gain magnitude one and total loop phase of 0° (or 360°) at the oscillation frequency. In practice the amplifier gain is made slightly larger so oscillation starts, and a nonlinear mechanism limits the amplitude.

The Wien bridge uses a lead-lag network: with equal R and C, f = 1/(2πRC) and the network attenuation is 1/3, so the amplifier must provide a gain of 3. The Hartley oscillator uses a tapped inductor with C: f = 1/(2π√(Leq C)), Leq = L1 + L2 + 2M. A crystal uses a quartz resonator whose equivalent circuit has very high Q, so its frequency is highly stable against temperature and device variation; it operates near series or parallel resonance depending on the circuit.

**Exam tip:** For the Wien bridge, derive the transfer function, set the imaginary part to zero, then apply the magnitude condition; this is the only oscillator analysis usually required.

## Quick self-check
1. What does negative feedback do to bandwidth? It extends it by the desensitivity factor (1 + Aβ).
2. Which topology increases both input and output resistance? Current-series feedback.
3. What gain must a Wien-bridge amplifier have? At least 3 for equal RC elements.
