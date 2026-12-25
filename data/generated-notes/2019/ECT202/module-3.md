# ANALOG CIRCUITS (ECT202) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats negative feedback and oscillators. It covers the general feedback structure, the four topologies and their effects on gain, bandwidth, noise, distortion and impedance, then oscillator classification, the Barkhausen criterion and the Wien bridge, Hartley and crystal oscillators.

## General feedback structure
With forward gain A and feedback factor beta, the error is X_e = X_s - beta X_o:
**A_f = A/(1 + A beta)**
- Loop gain A beta; desensitisation factor D = 1 + A beta.
- For A beta >> 1, A_f ~ 1/beta - nearly independent of A.
- 1 + A beta = 0 is the oscillation condition.
**Exam tip:** Draw the block diagram with X_s, X_e, X_o and X_f labelled.

## Effects of negative feedback
- Gain falls by (1 + A beta); bandwidth rises by the same factor (gain-bandwidth product roughly constant: upper cutoff multiplies, lower cutoff divides).
- Distortion generated inside the loop falls by (1 + A beta).
- Noise: the SNR improves only for noise originating inside the loop, not for noise entering with the input.
- Impedances change according to the topology.
**Exam tip:** Always add that the gain-bandwidth product is approximately constant.

## Four feedback topologies
- Voltage-series (series-shunt): R_in increases, R_out decreases.
- Voltage-shunt (shunt-shunt): R_in decreases, R_out decreases.
- Current-series (series-series): R_in increases, R_out increases.
- Current-shunt (shunt-series): R_in decreases, R_out increases.
- Rule: series at the input raises R_in and shunt lowers it; voltage sampling lowers R_out and current sampling raises it.
**Exam tip:** Identify the topology from the input and output nodes first, then list the impedance effects.

## Analysis of discrete BJT feedback circuits
- Voltage-series: an emitter resistor (or output-to-emitter divider) provides feedback; gain is stabilised, R_in rises, R_out falls.
- Voltage-shunt: collector-to-base resistor; R_in is reduced by Miller division, R_out falls, and transresistance A_f ~ -R_f.
- Method: identify the topology, break the loop (accounting for loading), find A and beta, then A_f = A/(1 + A beta).
**Exam tip:** beta is a ratio of like quantities (V/V or I/I) - examiners check this.

## Oscillators: classification and criterion
- Classification: sinusoidal (RC - Wien, phase shift; LC - Hartley, Colpitts; crystal) and non-sinusoidal (multivibrators, relaxation).
- Barkhausen criterion: sustained oscillation needs **A beta = 1** - unit magnitude and zero (or 360 degree) loop phase shift at f0.
- In practice A beta > 1 is set, and device nonlinearity limits the amplitude.
**Exam tip:** Begin every oscillator answer with the Barkhausen criterion.

## Wien bridge oscillator (analysis)
- The Wien network (R-C series branch and R-C parallel branch) supplies beta.
- With Z_s = R + 1/(j omega C) and Z_p = R/(1 + j omega R C):
  **beta = Z_p/(Z_s + Z_p) = 1/[3 + j(omega R C - 1/(omega R C))]**
- At **f0 = 1/(2 pi R C)** the imaginary part vanishes, beta = 1/3, so the amplifier needs **A = 1 + R_f/R1 = 3**, i.e., R_f = 2 R1.
- A lamp or diodes stabilise the amplitude.
**Exam tip:** The derivation of beta is explicitly required - practise until the 3 + j(...) form appears.

## Hartley and crystal oscillators
- Hartley: tapped-inductor LC oscillator with f0 = 1/(2 pi sqrt(C (L1 + L2 + 2M))); feedback fraction ~ L2/L1, so the gain must exceed L1/L2.
- Crystal: quartz behaves as a very high-Q RLC resonator; f_series = 1/(2 pi sqrt(L_s C_s)), with a slightly higher parallel resonance including C_p.
- Crystal Q of 10^4-10^6 gives extreme frequency stability.
**Exam tip:** Compare Hartley, Colpitts and crystal for stability - crystal wins on Q.

## Quick self-check
1. State the Barkhausen criterion. - A beta = 1 with zero total loop phase shift at f0.
2. Give f0 and the required gain for the Wien bridge. - f0 = 1/(2 pi R C) and A = 3.
3. Why does negative feedback widen bandwidth? - The upper cutoff multiplies by (1 + A beta) while the gain divides by it.
