# Signals and Systems (EET305) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies dynamic system representation using feedback structures and stability tests. It covers open-loop versus closed-loop systems, the effect of feedback, block diagram reduction, signal flow graphs and Mason's gain formula, the type and order of systems, pole-zero representation, the characteristic equation and the Routh stability criterion.

## Open-loop and closed-loop systems
- Open-loop: the input is applied without measuring the output; the output is not compared with the reference.
- Closed-loop: the output is fed back and the error drives the controller. For forward path G and feedback H, the closed-loop transfer function is T(s) = G/(1 + GH).
- Effect of feedback: reduces sensitivity to parameter variations, reduces the effect of disturbances (when they enter before the plant), changes bandwidth, and can improve or degrade stability.
- Negative feedback increases robustness at the cost of loop gain; positive feedback tends to increase gain and instability.

**Exam tip:** Compare sensitivity S = 1/(1 + GH) of open- and closed-loop configurations for a numerical example - a common 9-mark part.

## Block diagram reduction
Use standard rules to collapse a block diagram to a single block:
- Series: G₁G₂; parallel: G₁ ± G₂.
- Negative feedback loop: G/(1 + GH); positive feedback: G/(1 − GH).
- Moving a summing point ahead of/behind a block multiplies/divides by the block transfer function.
- Moving a take-off point across a block requires the inverse factor.
Reduce inner loops first; the final transfer function is C(s)/R(s).

## Signal flow graph and Mason's gain formula
An SFG has nodes for signals and branches for transfer functions. Mason's formula:
T = (Σ Pₖ Δₖ)/Δ,
Δ = 1 − ΣLᵢ + ΣLᵢLⱼ − ...,
where Pₖ is the k-th forward path gain, Lᵢ are individual loop gains, LᵢLⱼ products of non-touching loops, and Δₖ is the cofactor after removing loops touching path k.
Tiny example: P₁ = G₁G₂, L₁ = −G₁G₂H gives T = G₁G₂/(1 + G₁G₂H).

## Type, order and pole-zero representation
- Order: degree of the closed-loop characteristic polynomial = number of poles.
- Type: number of poles at the origin (integrators) of the open-loop transfer function.
- Pole-zero representation: G(s) = K·(s + z₁)(s + z₂).../(s + p₁)(s + p₂)...
- Poles determine natural response and stability; zeros shape the response and can block certain modes.
- Type determines steady-state error behaviour (type 0: finite position error; type 1: zero position, finite velocity error; type 2: finite acceleration error).

**Exam tip:** Distinguish clearly between order and type - examiners often ask for both from the same transfer function.

## Characteristic equation and Routh stability criterion
The closed-loop characteristic equation is 1 + G(s)H(s) = 0, i.e., D(s) = 0.

Routh array: arrange coefficients of D(s) = aₙsⁿ + ... + a₀ in rows; each new row is computed as a determinant ratio from the two rows above.

- The number of sign changes in the first column equals the number of right-half-plane roots.
- A zero first element is replaced by ε → 0; an all-zero row is replaced by the derivative of the auxiliary polynomial from the previous row.
- Special cases signal jω-axis roots; the auxiliary equation gives their values.

Tiny example: for s³ + 2s² + 2s + K, the array gives K < 4 for stability.

## Quick self-check
1. What is the closed-loop transfer function with negative feedback? - G/(1 + GH).
2. What does the type of a system indicate? - The number of open-loop poles at the origin, hence steady-state error behaviour.
3. How many right-half-plane roots does a Routh array with two sign changes indicate? - Two.
