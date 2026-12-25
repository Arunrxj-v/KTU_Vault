# Digital Signal Processing (EE407) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Digital filters are described by difference equations, but implementation needs block diagrams. This module compares IIR and FIR structures - direct, cascade, parallel and lattice forms for IIR; direct, cascade and lattice for FIR - and introduces signal flow graphs and transposed structures.

## IIR vs FIR systems
- **IIR:** h[n] has infinite length; the difference equation includes feedback from past outputs. Advantages: low order for a sharp response, computationally efficient. Drawbacks: nonlinear phase, possible instability, limit cycles.
- **FIR:** finite impulse response, no feedback. Advantages: always stable, can be exactly linear phase, easy window design. Drawback: high order (many coefficients) for sharp cutoff.

## IIR structures
With H(z) = Σ b_k z^{−k} / (1 + Σ a_k z^{−k}):
- **Direct Form I:** input samples through b coefficients, then output feedback through a coefficients - two delay lines.
- **Direct Form II:** a single delay line of order N - fewer memory elements but worse numerical behaviour.
- **Cascade form:** first/second-order sections in series; better coefficient sensitivity and stability control.
- **Parallel form:** partial-fraction expansion - a sum of sections in parallel.
- **Lattice:** reflection coefficients k with ladder coefficients; numerically robust, used in speech processing and adaptive filters.

## FIR structures
- **Direct form:** tapped delay line with coefficients h[0]...h[M−1] (transversal filter): y[n] = Σ h[k] x[n−k].
- **Cascade:** product of lower-order sections.
- **Lattice:** stage-by-stage prediction using reflection coefficients.
- **Linear-phase FIR:** if h[n] = ± h[M−1−n] (symmetric or antisymmetric), the phase is exactly linear with delay (M−1)/2. Types I-IV depend on symmetry and length parity; symmetric structures need half the multipliers.

## Signal flow graphs and transposed structures
A signal flow graph has nodes (signals) and directed branches (operations); a branch multiplier scales, and a node sums incoming signals.

The **transposition theorem:** reverse all branch directions, swap input and output, and keep the transmittances - the transfer function is unchanged. Transposed forms have the same H(z) with different internal scaling, which is useful for reducing word-length effects.

**Exam tip:** Practise drawing Direct Form I and II for a given H(z) and converting between them - a common exam question.

## Quick self-check
1. Which structure uses the fewest delays? - Direct Form II (canonical), N delays for order N.
2. Why are FIR filters preferred for linear phase? - A symmetric impulse response gives exactly linear phase.
3. What does transposition preserve? - The transfer function H(z).
