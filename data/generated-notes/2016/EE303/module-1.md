# Linear Control Systems (EE303) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the elements of a control system, open-loop versus closed-loop configurations, and the transfer-function representation of linear time-invariant systems. It develops the two standard tools for simplifying interconnections - block diagram reduction and Mason's gain formula on signal flow graphs - and then covers mathematical modelling of electrical and mechanical systems with the force-voltage, force-current, torque-voltage and torque-current analogies.

## Basic components of a control system
A control system drives a plant output towards a desired reference.
- Reference input and an error detector (comparator) forming error = reference - feedback.
- Controller that processes the error and produces a control signal.
- Plant/process and actuator acting on the physical system.
- Feedback sensor that measures the output and closes the loop.

**Exam tip:** Be able to draw and label a generic feedback block diagram, identifying each element for a given application.

## Open-loop and closed-loop systems
An open-loop system applies a fixed input without measuring the output; a closed-loop system feeds the output back and acts on the error.
- Open loop: simple and cheap but sensitive to disturbances and parameter changes. Example: a washing machine timer.
- Closed loop: accurate, reduces the effect of disturbances, but can be unstable and needs sensors. Example: a thermostat-controlled room heater.
- In T = G/(1+GH), sensitivity to plant variation is reduced by 1/(1+GH) where |GH| is large.

**Exam tip:** Compare servo (output follows a varying reference) and regulator (output held constant) systems - both are closed-loop.

## Transfer function
The transfer function of a linear time-invariant system is the ratio of the Laplace transforms of output to input with zero initial conditions:

G(s) = Y(s)/U(s)

- Defined only for LTI, causal systems; it hides internal structure.
- Poles are roots of the denominator, zeros are roots of the numerator.
- The time response is Y(s) = G(s)R(s) followed by inverse Laplace transform.

Tiny example: for d²y/dt² + 3dy/dt + 2y = u, G(s) = 1/(s² + 3s + 2) = 1/((s+1)(s+2)), poles at -1 and -2.

## Block diagram reduction
Rules: series blocks multiply; parallel blocks add or subtract; a feedback loop reduces to G/(1 ± GH); moving a take-off point or summing point across a block requires a compensating factor.

Algorithm: reduce inner loops first, combine series/parallel blocks, shift points as needed, and repeat until one block remains.

**Exam tip:** Check whether a summing point is before or after a take-off point before applying shift rules.

## Signal flow graphs and Mason's gain formula
An SFG represents variables as nodes and transfer functions as branches. Mason's gain formula is:

T = (Σ Pₖ Δₖ)/Δ

where Pₖ is the k-th forward-path gain, Δ = 1 - ΣLᵢ + ΣLᵢLⱼ - ΣLᵢLⱼLₖ + ..., and Δₖ is the cofactor obtained by deleting loops that touch path Pₖ.

- Loop gain is the product of branches around a closed loop; non-touching loops share no node.

Tiny example: forward path P₁ = G and loop L₁ = -GH give T = G/(1 + GH).

## Modelling of physical systems and analogies
Write element equations (Newton's law, Kirchhoff's laws), take Laplace transforms with zero initial conditions and eliminate intermediate variables.
- Translational: mass m d²x/dt² = ΣF; spring F = kx; dashpot F = b dx/dt.
- Rotational: J d²θ/dt² = ΣT; spring T = kθ; damper T = b dθ/dt.
- Force-voltage analogy: mass ↔ inductance, spring ↔ 1/C, dashpot ↔ resistance. Force-current analogy swaps duals: mass ↔ capacitance, spring ↔ 1/L. Torque-voltage and torque-current analogies mirror these for rotation.

**Exam tip:** Practise converting a mechanical system to its electrical analogue and verify the equations match term by term.

## Quick self-check
1. What is the closed-loop transfer function for G in the forward path and H in the feedback path (negative feedback)? - G/(1 + GH).
2. When does Mason's gain formula reduce to a simple single-loop result? - With one forward path and one loop: T = P₁/(1 - L₁).
3. In the force-voltage analogy, which electrical element corresponds to mass? - An inductor.
