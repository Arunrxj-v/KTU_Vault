# Linear Control Systems (MR301) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the elements of control systems, open- and closed-loop configurations, and the transfer-function representation used throughout the course. It covers block-diagram reduction and Mason's gain formula, then develops mathematical models of physical systems and the analogies between mechanical and electrical systems.

## Basic components and open/closed-loop systems
A control system has an input (reference or set point), a plant or process, a controller, an output, sensing elements, a feedback path and a comparator that forms the error. In an open-loop system the input drives the plant through the controller with no measurement of the output - a timer-based washing machine or a lawn sprinkler. In a closed-loop system the output is measured, fed back and compared with the reference, and the error drives the controller - a room thermostat or a speed governor. Closed loop improves accuracy and disturbance rejection and reduces sensitivity to parameter changes, but adds cost, complexity and possible instability. Examples include temperature control, speed control, position servos and traffic-light control.

## Transfer function
The transfer function is the ratio of the Laplace transform of the output to that of the input, with all initial conditions zero: G(s) = C(s)/R(s). It is defined for linear time-invariant systems. Poles are the roots of the denominator and zeros the roots of the numerator; the poles determine stability and the natural response. The characteristic equation 1 + G(s)H(s) = 0 gives the closed-loop poles.

## Block diagram reduction
Cascaded blocks multiply, parallel blocks add algebraically, and a feedback loop reduces to G/(1 ± GH) - the minus sign for negative feedback, giving G/(1 + GH). Rules for moving a summing point or a take-off point across a block let the diagram be simplified step by step. For a unity-feedback system, T(s) = G/(1 + G).

## Signal flow graph and Mason's gain formula
A signal flow graph represents variables as nodes and gains as directed branches. Mason's gain formula is T = (1/Δ) Σ Pk Δk, where Pk is the gain of the k-th forward path, Δ = 1 − ΣL1 + ΣL2 − ΣL3 + ... is the determinant (L1 individual loops, L2 products of non-touching loop pairs, and so on), and Δk is the determinant with the loops touching path k removed. **Exam tip:** list all forward paths and loops first, then check which loops touch each path.

## Modelling of mechanical and electrical systems
For a mass-spring-damper: m d²x/dt² + b dx/dt + kx = F, giving X(s)/F(s) = 1/(ms² + bs + k). For rotation: J d²θ/dt² + B dθ/dt + kθ = T, giving 1/(Js² + Bs + k). For a series RLC circuit: L di/dt + Ri + (1/C)∫i dt = e. With charge q as output, E(s)/Q(s) = Ls² + Rs + 1/C, so Q(s)/E(s) = 1/(Ls² + Rs + 1/C) - the same form as the mechanical system.

## Analogous systems
Force-voltage analogy: force ↔ voltage, mass ↔ inductance, damping ↔ resistance, spring stiffness ↔ 1/capacitance, velocity ↔ current, displacement ↔ charge. Force-current analogy: force ↔ current, mass ↔ capacitance, damping ↔ 1/resistance, spring ↔ 1/inductance, velocity ↔ voltage. Torque-voltage and torque-current analogies apply the same mapping to rotational systems. The analogy allows a mechanical system to be studied on an electrical network.

## Quick self-check
1. Define a transfer function. - The output-to-input Laplace ratio with zero initial conditions.
2. What does G/(1+GH) represent? - A negative-feedback loop with forward gain G and feedback H.
3. In the force-voltage analogy, what corresponds to mass? - Inductance.
