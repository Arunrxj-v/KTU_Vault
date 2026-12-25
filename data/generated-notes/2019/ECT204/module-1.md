# Signals and Systems (ECT204) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the language of signals and systems. It covers continuous-time (CT) and discrete-time (DT) signal models, their classification and basic operations, and the properties used to characterise systems (memory, causality, stability, linearity, time-invariance, invertibility). It then develops convolution for LTI systems and derives the stability and causality conditions for them.

## Elementary signals
Standard signals serve as building blocks: the unit impulse δ(t)/δ[n], unit step u(t)/u[n], ramp, real exponential e^{at}, complex exponential e^{jωt}, sinusoid, and rectangular pulse.

- δ(t) has unit area and is the identity element of convolution: x(t) * δ(t) = x(t).
- u(t) is the integral of δ(t); in DT, u[n] = Σ_{k=-∞}^{n} δ[k].
- A sinusoid A cos(ω0t + φ) has period T0 = 2π/ω0.

**Exam tip:** Sampling property of the impulse: ∫ x(t)δ(t − t0) dt = x(t0). It is used repeatedly in convolution.

## Classification of signals
- Deterministic vs random; periodic vs aperiodic (periodic if x(t) = x(t + T0) for some T0).
- Even and odd parts: x_e(t) = ½[x(t) + x(−t)], x_o(t) = ½[x(t) − x(−t)].
- Energy signals: E = ∫|x(t)|² dt (Σ|x[n]|² in DT), finite. Power signals have finite average power P = lim_{T→∞} (1/T)∫_{−T/2}^{T/2}|x(t)|² dt.
- Causal (zero for t < 0), anti-causal, and non-causal signals.

## Basic operations on signals
Time operations: shifting x(t − t0), scaling x(at), and reversal x(−t). Amplitude operations: addition, multiplication, and scaling. DT signals additionally allow decimation (down-sampling) and interpolation (up-sampling).

Example: from x(t) build x(2t − 3). First define v(t) = x(2t) (compression by 2), then x(2t − 3) = v(t − 3/2) (right shift by 3/2).

## Classification of systems
A system maps an input x to an output y. Key properties:

- Memoryless if y depends only on the present input.
- Causal if y depends only on present and past inputs.
- Stable (BIBO) if every bounded input gives a bounded output.
- Linear if T[a1x1 + a2x2] = a1T[x1] + a2T[x2] (superposition plus scaling).
- Time-invariant if x(t − t0) → y(t − t0).
- Invertible if distinct inputs give distinct outputs.

**Exam tip:** y(t) = x(t) + c is time-invariant but not linear, because it violates zero-input/zero-output. Check linearity first with the zero-input test.

## Convolution integral and sum
For an LTI system with impulse response h:

y(t) = x(t) * h(t) = ∫_{−∞}^{∞} x(τ) h(t − τ) dτ

y[n] = x[n] * h[n] = Σ_{k=−∞}^{∞} x[k] h[n − k]

Properties: commutative (x * h = h * x), associative ((x * h1) * h2 = x * (h1 * h2)), and distributive over addition. The graphical method has four steps: flip, shift, multiply, and integrate (sum) over the overlap.

## LTI stability and causality
- Causality: h(t) = 0 for t < 0 (h[n] = 0 for n < 0) ⇔ the system is causal.
- BIBO stability: ∫|h(t)| dt < ∞ (Σ|h[n]| < ∞) ⇔ the system is stable.

**Exam tip:** A causal system with h[n] = a^n u[n] is stable iff |a| < 1, since Σ|a|^n converges only then.

## Quick self-check
1. Is y(t) = x(t) cos(t) causal and time-invariant? It is causal and time-varying, since the factor cos(t) depends on t.
2. What is x(t) * δ(t − 2)? It is x(t − 2).
3. Give the stability condition for an LTI system. Its impulse response must be absolutely integrable (summable).
