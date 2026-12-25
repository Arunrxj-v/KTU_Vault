# CONTROL SYSTEMS (ECT307) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces control-system terminology and builds mathematical models of physical systems. It develops the transfer function, block-diagram reduction and the signal flow graph with Mason's gain formula - the foundation for all later analysis.

## Basic Components of Control Systems
A control system manages the behaviour of a plant so that its output follows a desired reference.
- Components: reference input, error detector (comparator), controller, plant/process, sensor (feedback element), disturbance inputs and output.
- Open-loop system: the input is applied without checking the output - e.g. a washing machine timer, a toaster.
- Closed-loop system: the output is fed back and compared with the reference to generate a corrective error signal - e.g. a thermostat-controlled heater, an automatic voltage regulator.
- Feedback improves accuracy and reduces sensitivity to disturbances and parameter variations, at the cost of potential instability and added hardware.
- **Exam tip:** give one real example for each type and list two advantages of closed-loop control.

## Mathematical Modelling of Electrical Systems
Use Kirchhoff's laws, element relations v_R = Ri, v_L = L di/dt, i_C = C dv/dt, and the Laplace transform with zero initial conditions.
- RLC series circuit: V(s) = (R + Ls + 1/(Cs)) I(s), so I(s)/V(s) = Cs/(LCs² + RCs + 1).
- Transfer function = ratio of Laplace transforms of output to input with zero initial conditions.
- Use node/mesh analysis and impedance Z_R = R, Z_L = Ls, Z_C = 1/(Cs).
- General form G(s) = N(s)/D(s), with the roots of D(s) the poles.

## Mathematical Modelling of Mechanical Translational Systems
- Elements: mass m (F = m ẍ), viscous damper b (F = b ẋ), spring k (F = kx).
- Force balance: m ẍ + b ẋ + k x = F(t) → (ms² + bs + k) X(s) = F(s).
- The mass-spring-damper transfer function X(s)/F(s) = 1/(ms² + bs + k) is directly analogous to the RLC circuit (force ↔ voltage, velocity ↔ current).
- Multi-mass systems need one differential equation per mass, solved as simultaneous equations.

## Transfer Function and Block Diagram Reduction
The transfer function G(s) = Y(s)/X(s) characterizes an LTI system with zero initial conditions.
- Closed loop (negative feedback): T(s) = G(s)/(1 + G(s)H(s)); open-loop: T = G(s).
- Block diagram algebra: combine series blocks (multiply), parallel blocks (add), eliminate feedback loops, move take-off points and summing points using equivalence rules.
- Rule: a take-off point can be moved past a block by multiplying by the block's transfer function; a summing point by dividing.
- **Exam tip:** reduce a multi-loop diagram step by step and show each simplified stage.

## Signal Flow Graph and Mason's Gain Formula
A signal flow graph (SFG) has nodes (variables) and directed branches (transmittances).
- Forward path P_k: a path from input to output without repeating nodes.
- Loop L_i: a closed path; loop gain is the product of branch gains around it.
- Individual loop pairs are non-touching if they share no node.
- Mason's gain formula: T = (1/Δ) Σ_k P_k Δ_k, where Δ = 1 − ΣL_i + ΣL_iL_j − ΣL_iL_jL_k + ..., and Δ_k is Δ with all loops touching path k removed.
- **Exam tip:** list all loops, all non-touching loop combinations and each forward path before substituting - the formula itself is simple, the bookkeeping is not.

## Quick self-check
1. What is the advantage of feedback? - It reduces sensitivity to disturbances and parameter changes and improves accuracy.
2. State the closed-loop transfer function for negative feedback. - T(s) = G(s)/(1 + G(s)H(s)).
3. Define Δ in Mason's gain formula. - The graph determinant: 1 minus sum of loop gains plus sum of products of pairs of non-touching loops, and so on.
