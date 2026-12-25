# Digital Signal Processing (MR362) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module treats the realization of digital filters as block diagrams and signal flow graphs. It compares IIR and FIR systems and describes direct, cascade, parallel and lattice structures for each, including transposed forms and linear-phase FIR filters.

## IIR and FIR systems
Digital filters are classified by the duration of their impulse response.
- IIR: `y[n] = -Σ_{k=1}^{N} a_k y[n-k] + Σ_{m=0}^{M} b_m x[n-m]`; feedback makes the impulse response infinite.
- FIR: `y[n] = Σ_{m=0}^{M-1} h[m] x[n-m]`; no feedback, impulse response of finite length.
- IIR advantages: lower order for a given magnitude specification, efficient; disadvantages: nonlinear phase, potential instability.
- FIR advantages: exact linear phase possible, always stable; disadvantages: higher order and more computation.
**Exam tip:** Compare on order, phase, stability and computation; this is a standard 5-mark question.

## Structures for IIR systems: direct form
A structure is an arrangement of adders, multipliers and delays implementing the difference equation.
- Direct Form I uses `M` delays on the input and `N` delays on the output, with `M+N+1` multipliers.
- Direct Form II (canonic) shares a single delay chain of length `max(M,N)`, reducing memory.
- Transposed direct form reverses the signal flow graph; it has the same transfer function with different numerical behaviour.
- Coefficient sensitivity is high for high-order direct forms.
**Exam tip:** Count delays to identify canonic form: one delay per distinct state.

## Cascade and parallel forms
Higher-order IIR filters are often factored into first- or second-order sections.
- Cascade form: `H(z) = H1(z) H2(z) ... Hk(z)`, each a biquad; good coefficient sensitivity and easy scaling.
- Parallel form: `H(z) = H1(z) + H2(z) + ... + Hk(z)`, implemented as parallel branches summed at the output.
- Both reduce sensitivity to coefficient quantization compared with one high-order direct form.
- Pairing poles with nearby zeros and ordering sections affects internal dynamic range.
**Exam tip:** Cascade is usually preferred for fixed-point IIR; parallel is convenient when the partial fractions are simple.

## Lattice structures for IIR
Lattice structures use reflection coefficients and are built from cascaded lattice stages.
- They are robust to coefficient quantization and preserve stability if `|ki| < 1`.
- All-pole lattice realizes the denominator; adding a ladder section realizes zeros.
- They are useful in adaptive filtering and speech processing.
- The structure is modular, which suits hardware implementation.
**Exam tip:** The stability condition `|ki| < 1` for all reflection coefficients is the key fact.

## Structures for FIR systems
FIR filters also have direct, cascade and lattice realizations.
- Direct form: a tapped delay line with `M` multipliers, `M-1` delays and an `M`-input adder.
- Cascade form: factor `H(z)` into second-order sections, each realized as a small FIR.
- Lattice FIR: uses reflection coefficients; convenient for linear prediction and adaptive filters.
- Linear-phase FIR filters can exploit symmetry to halve the number of multipliers.
**Exam tip:** For a linear-phase FIR of even length, use the symmetry `h[n] = ±h[M-1-n]` to reduce multipliers by half.

## Linear phase FIR filters
A filter has linear phase if its phase response is `-αω` over the passband, giving constant group delay.
- Sufficient condition: the impulse response is symmetric (`h[n] = h[M-1-n]`) or anti-symmetric.
- Four types exist based on symmetry and length (odd/even), each suited to different filters (lowpass, highpass, etc.).
- Linear phase preserves waveform shape, which matters in image and data transmission.
- The price is a longer filter for the same magnitude response.
**Exam tip:** Type I (symmetric, odd length) can realize all filter types except highpass/bandstop restrictions of even-length symmetric filters.

## Signal flow graphs and transposed structures
A signal flow graph represents a difference equation as nodes (signals) and directed branches (operations).
- Mason's gain formula gives the transfer function from the graph.
- Transposition theorem: reverse all branch directions, swap input and output, and keep branch gains; the transfer function is unchanged.
- Transposed direct form often has better finite-word-length performance and a shorter critical path.
- SFGs make it easy to derive alternative implementations and to check equivalence.
**Exam tip:** When asked for a transposed structure, redraw rather than guess: reverse arrows, swap input/output, and rejoin nodes.

## Quick self-check
1. Which structure is canonic for an IIR filter? Answer: Direct Form II, using `max(M,N)` delays.
2. What condition ensures a lattice IIR filter is stable? Answer: All reflection coefficients satisfy `|ki| < 1`.
3. What property gives an FIR filter exact linear phase? Answer: A symmetric (or anti-symmetric) impulse response.

