# Digital Signal Processing (AE306) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module concerns the realisation of digital filters: how a transfer function becomes a flow graph or block diagram. It distinguishes IIR and FIR systems and presents the main structures - direct, cascade, parallel and lattice - plus linear-phase FIR filters, signal flow graphs and transposed forms.

## Introduction to IIR and FIR systems
An LTI system is described by the difference equation y[n] = −Σ_{k=1}^{N} a_k y[n−k] + Σ_{k=0}^{M} b_k x[n−k], with transfer function H(z) = B(z)/A(z). IIR systems have feedback (A(z) ≠ 1) and an infinite impulse response; FIR systems have A(z) = 1 and a finite impulse response of length M+1. IIR filters achieve sharp selectivity with few coefficients but can have non-linear phase and stability issues; FIR filters can be exactly linear phase and are always stable, at the cost of higher order.

## Structures for IIR systems: direct form
Direct Form I uses separate delay chains for input and output: w[n] = Σ b_k x[n−k] followed by y[n] = w[n] − Σ a_k y[n−k]. Direct Form II shares a single delay line by ordering the numerator and denominator blocks as one all-pole section followed by an all-zero section, saving memory. The transposed direct form reverses the signal flow and often has better numerical behaviour.

## Cascade-form structures
H(z) factors into a product of first- and second-order sections, H(z) = Π H_i(z), each realised as a direct-form biquad. Pairing poles with zeros and ordering sections controls dynamic range and reduces coefficient sensitivity, which is why cascade form is favoured in practice.

## Parallel-form structures
By partial-fraction expansion, H(z) = C + Σ H_i(z) is realised as parallel second-order sections whose outputs are summed. Each section processes the input independently, which suits parallel hardware and can reduce quantisation sensitivity; it requires distinct poles.

## Lattice structures for IIR systems
A lattice realises all-pole (AR) and pole–zero (ARMA) systems using reflection coefficients k_i and ladder coefficients. Stages have the form f_m[n] = f_{m−1}[n] + k_m g_{m−1}[n−1], g_m[n] = k_m f_{m−1}[n] + g_{m−1}[n−1]. They are modular, robust to coefficient rounding, and used in speech coding (LPC).

## Structures for FIR systems: direct form
The FIR convolution y[n] = Σ_{k=0}^{M} h[k] x[n−k] is a tapped delay line with multipliers h[k] and an adder. The transposed direct form reverses this graph. For linear-phase filters the symmetric coefficients can be shared, roughly halving the multipliers.

## Cascade-form structures for FIR
The FIR transfer function is factored into second-order sections (zero pairs), each realised directly. It is less common for FIR than for IIR but can reduce multiplier count and improve numerical behaviour.

## Lattice structure for FIR
FIR lattice stages use reflection coefficients with f_m[n] = f_{m−1}[n] + k_m g_{m−1}[n−1] and g_m[n] = k_m f_{m−1}[n] + g_{m−1}[n−1]; the output is a ladder combination. The structure is modular, guarantees minimum phase when all |k_m| < 1, and supports linear-phase designs.

## Linear-phase FIR filters
A filter has exactly linear phase when h[n] = ±h[M−n] (symmetry or antisymmetry). Then H(e^{jω}) = e^{−jωM/2}·A(ω) (times j for antisymmetric types), where A(ω) is real, so the phase delay is constant M/2 samples and group delay is flat. There are four types (I–IV) depending on symmetry and even/odd length; Types II and IV have a zero at ω = π and cannot realise high-pass or band-stop filters. **Exam tip:** remember that symmetry gives linear phase and constant group delay.

## Signal flow graphs and transposed structures
A signal flow graph represents a filter with nodes (signals) and directed branches (multipliers and unit delays). The transposition theorem reverses all arrows, swaps input and output, changes adders to branches and branches to adders, preserving the transfer function. Transposed forms usually have fewer delay elements.

## Quick self-check
1. Why does Direct Form II use fewer delay elements than Direct Form I? It shares one delay line between the numerator and denominator sections.
2. What condition gives an FIR filter exactly linear phase? Coefficient symmetry or antisymmetry about the midpoint.
3. What does the transposition theorem preserve? The transfer function of the signal flow graph.
