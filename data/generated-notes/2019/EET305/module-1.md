# Signals and Systems (EET305) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces continuous-time and discrete-time signals and systems. It covers elementary signals, classification and representation, signal operations, system properties such as time invariance, linearity, causality, memory and stability, the convolution integral and sum, and the impulse and step response of systems.

## Elementary signals and classification
Elementary signals form the building blocks of all signal analysis:
- Unit impulse δ(t): zero everywhere except t = 0, with unit area; δ[n] = 1 at n = 0.
- Unit step u(t): 1 for t ≥ 0; the impulse is its derivative.
- Ramp, exponential, sinusoidal and sinc signals.
- Continuous-time (CT) versus discrete-time (DT); analog versus digital (quantised DT).
- Deterministic versus random; periodic (x(t) = x(t + T), fundamental period T) versus aperiodic.
- Energy signal: 0 < E < ∞, average power zero (E = ∫|x|²dt). Power signal: 0 < P < ∞, infinite energy (P = lim (1/T)∫|x|²dt).

**Exam tip:** Check periodicity of sums of sinusoids by testing whether T₁/T₂ is rational - a standard trick question.

## Signal operations
- Time shifting: x(t - t₀) delays the signal.
- Time scaling: x(at) compresses for a > 1 and expands for 0 < a < 1.
- Time reversal: x(-t).
- Amplitude operations: addition, multiplication, scaling.
- Apply operations in the correct order; for x(at - b), shift and scale carefully.

## Properties of systems
A system maps input x to output y.
- Linearity: superposition - T{a₁x₁ + a₂x₂} = a₁T{x₁} + a₂T{x₂}.
- Time invariance: a shifted input produces the same shifted output.
- Causality: output at any time depends only on present and past inputs.
- Memory: memoryless if output depends only on the present input; otherwise it has memory (integrators, delays).
- Stability: every bounded input produces a bounded output (BIBO).
- Invertibility: distinct inputs produce distinct outputs.

**Exam tip:** Prove or disprove each property with a counterexample for non-linear/non-time-invariant systems - examiners expect the counterexample explicitly.

## Convolution integral and sum
For LTI systems, y = x * h.
- CT: y(t) = ∫ x(τ)h(t - τ)dτ.
- DT: y[n] = Σ x[k]h[n - k].
Properties: commutative, associative, distributive; convolution with δ shifts the signal: x(t) * δ(t - t₀) = x(t - t₀).
Tiny example: u(t) * u(t) = t·u(t) (ramp).
Graphical method: flip h, shift, multiply, integrate the overlap area for each t.

## Impulse and step response
- The impulse response h(t) completely characterises an LTI system.
- Step response s(t) = h(t) * u(t) = ∫ h(τ)dτ, so h(t) = ds/dt.
- BIBO stability condition: ∫|h(t)|dt < ∞ (CT) or Σ|h[n]| < ∞ (DT).
- Causality condition: h(t) = 0 for t < 0.
- For DT systems, h[n] and s[n] = Σ h[k] relate similarly.

**Exam tip:** Link the three facts together: absolute summability of h gives stability, h zero for negative time gives causality - a frequent 3-mark question.

## Quick self-check
1. State the superposition property. - The response to a weighted sum of inputs equals the weighted sum of responses.
2. When is an LTI system BIBO stable? - When its impulse response is absolutely integrable/summable.
3. What is u(t) * δ(t - 2)? - u(t - 2).
