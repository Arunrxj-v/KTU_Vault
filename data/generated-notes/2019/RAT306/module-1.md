# Signals and Systems (RAT306) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces elementary signals, the classification and representation of continuous-time and discrete-time signals, signal operations, the classification of systems, and the differential and difference equation representation of systems.

## Elementary signals and classification
Signals are functions that carry information, usually varying with time.
- Continuous-time x(t) versus discrete-time x[n]; analog versus digital.
- Basic signals: unit impulse δ(t) or δ[n], unit step u(t), ramp, sinusoid and exponential e^(at).
- Classification: periodic/aperiodic, even/odd, energy/power, causal/non-causal and deterministic/random.
- Energy E = ∫|x(t)|²dt; average power P = lim (1/T)∫|x(t)|²dt over a period.
**Exam tip:** Sketch δ(t), u(t) and r(t) with their discrete versions and state u(t) = ∫δ(τ)dτ, δ(t) = du/dt.

## Signal operations
- Time operations: shifting x(t − t0), scaling x(at) and reversal x(−t); apply them in a consistent order.
- Amplitude operations: addition, multiplication and scaling.
- Example: x(2t − 3) is x(t) compressed by 2 after a shift of 3.
**Exam tip:** Practise x(at + b) with a small sketch - the order of operations is a common trap.

## Classification of systems
- Static/dynamic (memoryless or not), causal/non-causal, linear/nonlinear, time-invariant/time-variant, stable/unstable and invertible.
- A system is linear if it obeys superposition: input a x1 + b x2 gives output a y1 + b y2.
- A system is time-invariant if a delayed input produces the same delayed output.
- BIBO stability: every bounded input produces a bounded output.
**Exam tip:** For y(t) = t x(t), show that linearity holds but time invariance fails.

## Differential and difference equation representation
- Continuous-time LTI systems are described by constant-coefficient differential equations: a_n y^(n) + ... + a0 y = b_m x^(m) + ... + b0 x.
- Discrete-time systems are described by difference equations: y[n] = −Σ a_k y[n−k] + Σ b_j x[n−j].
- The complete response is the sum of the natural (homogeneous) response and the forced (particular) response.
**Exam tip:** Write the difference equation of a two-point moving average y[n] = (x[n] + x[n−1])/2.

## Quick self-check
1. Is x[n] = cos(0.2πn) periodic? - Yes, with period N = 10.
2. What is a causal system? - A system whose output depends only on present and past inputs.
3. Test y(t) = t x(t) for time invariance. - A shifted input gives t x(t − t0), not (t − t0)x(t − t0), so it is time-variant.
