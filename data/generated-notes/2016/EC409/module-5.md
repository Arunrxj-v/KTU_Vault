# Control Systems (EC409) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module treats control systems with digital controllers: sampling, the z-domain and pulse transfer functions. It covers open- and closed-loop sampled systems, sample-and-hold circuits, z-transform analysis, stability testing with Jury's test, and conversion of difference equations to transfer functions.

## Sampled-data systems
Definition: Systems where signals are sampled at discrete instants, usually by a digital controller.
- Structure: continuous plant -> sampler -> digital controller -> zero-order hold -> plant.
- The sampler converts continuous signals to impulse trains; the hold reconstructs a piecewise-constant signal.
- Open-loop sampled system: pulse transfer function G(z) = Z{G(s)} with hold effects where needed.
- Closed loop: C(z)/R(z) = G(z)/(1 + G(z)H(z)).
- Sampling introduces delay (half a sample on average), possible aliasing, and limits achievable bandwidth.
**Past KTU question:** Explain open loop and closed loop sampled control systems with schematic.

## Sample-and-hold circuits
Definition: Circuits that hold a sampled value while conversion or computation occurs.
- A typical S/H has an analog switch, hold capacitor and buffer amplifier; acquisition time, droop and aperture jitter are key specs.
- The zero-order hold is the mathematical model: Gh(s) = (1 - e^(-sT))/s.
- ZOH is the usual interface in digital control; ideal reconstruction needs a low-pass filter.
**Past KTU question:** Write notes on sample and hold circuits.

## z-transform and pulse transfer functions
Definition: The discrete-domain equivalent of the Laplace transform.
- X(z) = sum x(kT)z^-k; a delay is z^-1; s = a maps to z = e^(aT).
- Pulse transfer function: G(z) = Z{G(s)}, or with ZOH multiply by (1 - z^-1)/s.
- Difference equation to transfer function: take the z-transform with zero initial conditions.
- Example: y(k+3) + a y(k+2) + b y(k+1) + c y(k) = u(k+1) + u(k) gives Y(z)/U(z) = (z + 1)/(z^3 + a z^2 + b z + c).
**Past KTU question:** A discrete-time system is represented by the difference equation ... find the transfer function Y(z)/U(z); obtain the pulse transfer function of the system shown.

## Stability and Jury's test
Definition: A linear discrete system is stable iff all poles lie inside the unit circle.
- The bilinear transformation maps the unit circle to the imaginary axis, so Routh can then be applied.
- Jury's test: build the Jury array from the characteristic polynomial; necessary conditions include a_n > 0 and |a0| < a_n, and further row-based conditions must hold.
- For F(z) = z^4 - 1.72z^3 + 1.05z^2 - 0.269z + 0.025, evaluate the array row by row and check each condition.
- Marginal case: poles on the unit circle give oscillation, not decay.
**Past KTU question:** Explain Jury's stability test for discrete control systems; use Jury's test to check the stability of z^4 - 1.2z^3 + 0.22z^2 + 0.05z - 0.001 = 0.

## Quick self-check
1. What is the stability region in the z-plane?
   Answer: The interior of the unit circle.
2. What is the z-transform of a unit delay?
   Answer: z^-1.
3. What does a zero-order hold do?
   Answer: It holds each sampled value constant until the next sample, with Gh(s) = (1 - e^(-sT))/s.
