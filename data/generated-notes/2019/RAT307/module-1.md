# Control Systems (RAT307) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the language of control engineering: what a control system is, why feedback is used, and how a physical system is represented by a transfer function. It then shows how to reduce interconnected models using block diagrams and signal flow graphs, with Mason's gain formula as the fastest route to an overall transfer function.

## Introduction and classification of control systems
A control system is an arrangement of components that regulates a physical quantity (the output) to a desired value (the input) with minimum error. Systems are classified by the nature of the input (open-loop vs closed-loop), the type of signal (continuous or discrete), linearity (linear or non-linear) and time behaviour (time-invariant or time-varying). In an open-loop system the controller acts on a calibrated basis without measuring the output (a washing-machine timer); in a closed-loop system the output is measured and the error is used to correct it (a thermostat).

Key points: feedback reduces sensitivity to parameter variations and disturbances; the comparison element forms the error e = r − b; feedback can also cause instability.

**Exam tip:** be ready to distinguish open-loop and closed-loop systems with one practical example each - a standard 3-mark question.

## Principles of automatic control
Automatic control means the system performs its correcting action without a human operator. The basic elements are the reference input, error detector, controller, plant (process), disturbance input and feedback path. Two fundamental roles exist: a *regulator* holds the output at a constant set point (voltage regulation, temperature control), while a *servomechanism* makes the output follow a changing command (antenna tracking, robot arm positioning).

## Feedback control systems - practical examples
Negative feedback is the backbone of control: the output is fed back and subtracted from the reference. Everyday examples are room-temperature control, motor speed regulation, voltage stabilisers, automatic door openers and float-operated water-level control.

Key points: negative feedback improves accuracy, widens bandwidth and reduces the effect of noise and non-linearities; the price is greater complexity and the risk of oscillation. Positive feedback drives the system away from equilibrium and is used deliberately only in oscillators and bistable circuits.

## Transfer function
The transfer function is defined as G(s) = C(s)/R(s): the ratio of the Laplace transform of the output to that of the input, with all initial conditions zero. It exists only for linear time-invariant (LTI) systems.

Procedure: (1) write the system's integro-differential equations; (2) take Laplace transforms assuming zero initial conditions; (3) eliminate intermediate variables; (4) form the output/input ratio.

Properties: it depends only on system parameters, not on the input; it is characterised by its poles and zeros; the poles determine the natural response and the zeros shape the forced response.

Tiny example: an RC low-pass network with output across C obeys C(s)/R(s) = (1/RC)/(s + 1/RC), a first-order pole at s = −1/RC.

## Transfer functions of electrical, mechanical and electromechanical systems
**Electrical:** apply KVL/KCL in the s-domain using impedances, exactly as in AC steady-state analysis. Series RLC with output across C gives 1/(LC s² + RC s + 1).

**Mechanical translational:** from Newton's second law, m ẍ + c ẋ + k x = F ⇒ X(s)/F(s) = 1/(m s² + c s + k). Rotary form: J θ̈ + B θ̇ + K θ = T.

**Electromechanical (armature-controlled DC motor):** back emf e_b = K_b ω, torque T = K_t i, electrical V = R i + L di/dt + e_b, mechanical J ω̇ + B ω = T − T_L. Eliminating the current gives a second-order transfer function from armature voltage to speed.

**Exam tip:** the DC-motor derivation (combining electrical and mechanical equations) is a recurring 9-mark question - state your assumptions (linear magnetic circuit, constant field) before you start.

## Block diagram reduction
A block diagram shows each component's function and the signals flowing between them. Reduction rules: series blocks multiply; parallel blocks add; a pick-off point or summing junction may be moved across a block only with a compensating block; a feedback loop reduces to G/(1 ± GH).

Algorithm: collapse inner loops first, then combine series/parallel blocks, then shift take-off points to expose remaining loops; apply superposition when several inputs exist.

## Signal flow graph and Mason's gain formula
A signal flow graph uses nodes (variables) and directed branches carrying gains. Terms to know: source node, sink node, forward path, loop, and non-touching loops.

Mason's gain formula: T = (1/Δ) Σ_k P_k Δ_k, where Δ = 1 − Σ L_i + Σ L_i L_j (pairs of non-touching loops) − ..., and Δ_k is the cofactor of the k-th forward path (delete every loop touching it).

**Exam tip:** list forward paths, individual loops and non-touching loop pairs *before* substituting - most marks are lost in loop bookkeeping.

## Quick self-check
1. Define a transfer function and give two of its properties. - C(s)/R(s) with zero initial conditions; it is independent of the input and valid only for LTI systems.
2. What is the reduced form of a negative feedback loop? - G/(1 + GH).
3. State Mason's gain formula. - T = Σ P_k Δ_k / Δ, with Δ = 1 − Σ L_i + Σ L_i L_j − ...
