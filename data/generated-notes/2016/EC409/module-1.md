# Control Systems (EC409) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module establishes the mathematical description of control systems. It starts with the open-loop versus closed-loop distinction, derives differential equations for mechanical and electrical plants, and introduces transfer functions, block-diagram reduction, signal flow graphs and Mason's gain formula. These tools are used throughout the later analysis modules.

## Open-loop and closed-loop systems
Definition: An open-loop system applies an input without using feedback; a closed-loop system measures the output and corrects the input.
- Open loop: simple and cheap, but sensitive to disturbances and parameter drift.
- Closed loop: accurate and disturbance-rejecting, but can be unstable and needs sensors and actuators.
- Example: a toaster (open loop) versus a thermostat-controlled oven (closed loop).
- The feedback structure has a reference, error signal, controller, plant, sensor and summing junction.
**Past KTU question:** Distinguish between open loop and closed loop control system with an example.

## Modelling mechanical and electrical systems
Definition: Writing the governing differential equations of a physical plant.
- Translational: m d2x/dt2 = sum F. Rotational: J d2theta/dt2 + B dtheta/dt + K theta = T.
- Analogies: mass <-> inductance, damping <-> resistance, spring <-> 1/capacitance.
- Electrical networks give L di/dt + Ri + q/C = V, analysed by node or mesh equations.
- Force-voltage analogy: force <-> voltage, velocity <-> current, mass <-> inductance, damper <-> resistance, spring <-> elastance.
- Force-current analogy: force <-> current, velocity <-> voltage, mass <-> capacitance, spring <-> inductance.
**Past KTU question:** Write the differential equations governing the mechanical rotational system and determine the transfer function; write the differential equations governing the mechanical system; draw force-voltage and force-current analogous circuits and verify with mesh and node equations.

## Transfer functions
Definition: The ratio of the Laplace transform of the output to that of the input, with zero initial conditions.
- G(s) = Y(s)/U(s) for a linear time-invariant system.
- Poles are the roots of the denominator (natural modes); zeros are the roots of the numerator.
- It captures input-output behaviour but hides internal state and cannot directly handle initial conditions.
- Limitations: valid only for LTI systems; nonlinearities must be linearised; internal state is lost.
**Past KTU question:** List out the limitations of the transfer function approach.

## Block diagram reduction
Definition: Algebraically simplifying interconnected blocks into a single transfer function.
- Series: multiply. Parallel: add. Feedback: G/(1 -+ GH), with 1 + GH for negative feedback.
- Moving pick-off points and summing junctions across blocks requires reciprocal adjustments.
- Example: reduce a three-loop diagram step by step, combining the innermost loop first.
**Past KTU question:** Determine the overall transfer function using block reduction rules; convert the given block diagram to a signal flow graph and determine C(s)/R(s).

## Signal flow graphs and Mason's gain formula
Definition: A graph of nodes and directed branches representing the system equations.
- Forward path gain: product of branches along a path from input to output.
- Individual loop gain: product of branches around a loop.
- Mason's formula: T = (1/Delta) sum Pk Deltak, where Delta = 1 - sum Li + sum (non-touching LiLj) - ... and Deltak is the cofactor of path k.
- Example: for two touching loops, Delta = 1 - L1 - L2; for non-touching loops add + L1L2.
**Past KTU question:** Explain Mason's gain formula and find the overall transfer function; find the overall transfer function using Mason's gain rule from the SFG.

## Quick self-check
1. Give the closed-loop transfer function in terms of G and H.
   Answer: G/(1 + GH) for negative feedback.
2. Which analogy maps mass to inductance?
   Answer: The force-voltage analogy.
3. State Mason's gain formula.
   Answer: T = (1/Delta) sum Pk Deltak.
