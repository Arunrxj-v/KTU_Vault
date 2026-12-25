# SIGNALS AND SYSTEMS (EC202) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces continuous-time and discrete-time signals and systems: elementary signals, classification, basic operations, system properties, and the convolution operation that connects an input to the output of linear time-invariant systems. Stability and causality of LTI systems are characterised in the time domain.

## Signals: classification and basic operations
A signal is a function representing a physical quantity varying with time (or another independent variable).
- **Continuous-time (CT)** signals are defined for all t; **discrete-time (DT)** signals only at integer n (often samples x[n] = x(nTs)).
- **Classification:** deterministic vs random, periodic vs aperiodic, even vs odd (x(-t) = x(t) or -x(t)), energy vs power (energy: integral |x|^2 dt < infinity; power: finite average power, e.g., periodic signals).
- **Operations:** time shifting x(t - t0), time scaling x(at), reversal x(-t), amplitude scaling, addition, and multiplication.
**Exam tip:** Draw x(at) carefully - a > 1 compresses, 0 < a < 1 stretches; for x(at - b) rewrite it as x(a(t - b/a)) and scale first, then shift by b/a.

## Elementary signals
- **Unit impulse:** delta(t) with integral delta(t)dt = 1, delta(t) = 0 for t != 0; sampling property integral x(t)delta(t - t0)dt = x(t0). In DT: delta[n] = 1 at n = 0.
- **Unit step:** u(t) = 1 for t >= 0 (0 otherwise); du/dt = delta(t), and integral from -inf to t of delta = u(t).
- **Unit ramp:** r(t) = t u(t).
- **Exponential:** e^(s t) with s = sigma + j omega - covers decaying/ growing sinusoids: e^(j omega t) = cos omega t + j sin omega t.
- **Sinusoidal, rectangular pulse, signum, sinc** (sin(pi t)/(pi t)).
**Exam tip:** Express a rectangular pulse as a difference of two steps - a standard simplification.

## Systems: representation and classification
A system maps an input x to an output y.
- **Memory:** memoryless (y depends only on present x) vs with memory (depends on past/future).
- **Causal:** output depends only on present and past inputs - no future dependence.
- **Stable (BIBO):** every bounded input gives a bounded output.
- **Linear:** superposition holds: T[a x1 + b x2] = a T[x1] + b T[x2].
- **Time-invariant:** a shifted input gives the same shifted output.
- **Invertible:** distinct inputs give distinct outputs, allowing an inverse system.
**Exam tip:** Test each property with a counterexample - e.g., y(t) = t x(t) is linear but time-varying.

## Convolution
For LTI systems, y(t) = x(t) * h(t) = integral x(tau) h(t - tau) dtau, and y[n] = sum x[k] h[n - k].
- Properties: commutative, associative, distributive; convolution with delta(t) reproduces the signal.
- **CT example:** x(t) = u(t), h(t) = e^(-a t) u(t) gives y(t) = (1/a)(1 - e^(-a t)) u(t).
- **DT example:** x[n] = u[n], h[n] = u[n] gives y[n] = (n + 1) u[n].
- Graphical method: flip h, shift, multiply and integrate (or sum).
**Exam tip:** Do the flip-shift-multiply-integrate sketch - most marks are for limits, not arithmetic.

## LTI system properties from the impulse response
- **Causality:** h(t) = 0 for t < 0 (h[n] = 0 for n < 0).
- **Stability (BIBO):** absolutely integrable impulse response: integral |h(t)| dt < infinity (sum |h[n]| < infinity for DT).
- **Memoryless:** h(t) = K delta(t).
- **Invertibility:** exists h_inv with h * h_inv = delta(t).
- Step response is the integral (running sum) of the impulse response.
**Exam tip:** For h(t) = e^(2t) u(t), stability fails (grows) but causality holds - examiners love that combination.

## Quick self-check
1. State the convolution sum and its role. - y[n] = sum x[k]h[n-k]; it gives the LTI output from input and impulse response.
2. What are the BIBO and causality conditions on h(t)? - Absolute integrability and h(t) = 0 for t < 0.
3. Is y(t) = x(t - 1) + x(1 - t) causal? - No: x(1 - t) depends on future values for t < 0.
