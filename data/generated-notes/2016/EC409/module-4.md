# Control Systems (EC409) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module presents the state-space description of systems, which handles multiple inputs and outputs, internal state and initial conditions. It covers the state model, its relationship to transfer functions, the state transition matrix, and controllability/observability tests (Kalman and Gilbert).

## State model
Definition: A system description by first-order vector equations.
- xdot = Ax + Bu; y = Cx + Du.
- State variables are the minimal set whose initial values plus inputs determine future behaviour.
- Electrical network example: choose capacitor voltages and inductor currents as states and write KCL/KVL.
- Example: a series RLC network with x1 = iL and x2 = vC gives a 2x2 A matrix.
**Past KTU question:** Obtain the state model of the electrical network by choosing v1(t) and v2(t) as state variables; obtain a state model for the circuit shown.

## From transfer function to state model
Definition: Realisations that implement a given G(s) with integrators and gains.
- Controllable canonical form: coefficients appear in the last row of A, with B = [0 ... 1]'.
- Observable canonical form: the transposed structure, with coefficients in C.
- Phase-variable form: a chain of integrators with feedback from the output.
- Relationship: G(s) = C(sI - A)^-1 B + D; the eigenvalues of A are the system poles.
- Example: G(s) = (3s^2 + s + 2)/(s^3 + 2s^2 + 14s + 8) gives phase-variable matrices directly from the coefficients.
**Past KTU question:** Discuss the relationship between state equation and transfer function with an example; represent it in state-space model in phase variable form; obtain a state model of a system whose transfer function is given.

## State transition matrix
Definition: Phi(t) = e^(At), which maps the state at time 0 to time t: x(t) = Phi(t)x(0).
- Solution: x(t) = Phi(t)x(0) + integral Phi(t - tau)Bu(tau)dtau.
- Properties: Phi(0) = I; Phi(t1 + t2) = Phi(t1)Phi(t2); Phi(-t) = Phi(t)^-1; dPhi/dt = A Phi.
- Computation: Laplace method Phi(t) = L^-1[(sI - A)^-1], the series I + At + (At)^2/2! + ..., or diagonalisation.
- Example: A = [[0,1],[-2,-3]] gives Phi(t) with e^-t and e^-2t terms.
**Past KTU question:** List out the properties of the state transition matrix; find Phi(t) given A using the Laplace transform method; determine the state transition matrix of A.

## Controllability and observability
Definition: Controllability means inputs can drive the state anywhere in finite time; observability means the state can be deduced from outputs.
- Kalman's tests: the controllability matrix [B AB A^2B ...] must have rank n; the observability matrix [C; CA; CA^2; ...] must have rank n.
- Gilbert's test uses the diagonal/Jordan form: each input must connect to each distinct eigenvalue mode, and each mode must appear in the output.
- Kalman's test is simpler computationally; Gilbert's test gives physical insight for repeated eigenvalues.
- Loss of controllability or observability shows up as pole-zero cancellation in the transfer function.
**Past KTU question:** Apply Kalman's test to find whether the system is completely observable; explain Kalman's test and Gilbert test for observability; check controllability and observability using Kalman's test.

## Advantages of state space
Definition: Why use the state model instead of a transfer function.
- It handles MIMO systems naturally and includes internal state and initial conditions.
- It extends to time-varying and nonlinear systems (in linearised form) and bridges to optimal control (LQR, Kalman filter).
- Digital implementation is direct; eigenvalues give stability (continuous: right half-plane; discrete: outside the unit circle).
**Past KTU question:** What are the advantages of using the state-space approach; list out the advantages of the state-space technique.

## Quick self-check
1. Write the general state-space equations.
   Answer: xdot = Ax + Bu, y = Cx + Du.
2. How is the transfer function recovered from a state model?
   Answer: G(s) = C(sI - A)^-1 B + D.
3. State two properties of the state transition matrix.
   Answer: Phi(0) = I and Phi(t1 + t2) = Phi(t1)Phi(t2).
