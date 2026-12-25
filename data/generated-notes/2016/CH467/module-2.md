# Process Modeling and Simulation (CH467) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module develops lumped-parameter dynamic models - the ordinary differential equations that describe well-mixed tanks, reactors and simple thermal systems - and shows how they are solved, linearised and analysed for stability.

## Lumped balances as ODE systems
For a well-mixed volume V with flow F and concentration c_A:

- CSTR component balance: V dc_A/dt = F c_A0 - F c_A + r_A V; at steady state 0 = F(c_A0 - c_A) + r_A V.
- For first-order reaction r_A = -k c_A, the steady state gives c_A = c_A0/(1 + kτ) with residence time τ = V/F.
- Liquid level: A dh/dt = F_in - F_out (lumped tank model).
- Energy balance: ρV c_p dT/dt = ρF c_p (T_0 - T) + (-ΔH) r V + Q.

A set of n first-order ODEs is written in state-space form dx/dt = f(x, u), y = g(x, u), where x is the state vector, u the inputs and y the outputs.

**Exam tip:** for a single CSTR, the time constant is τ = V/F and the response to a step becomes slower as τ increases.

## Linearisation and transfer functions
Nonlinear models are linearised around a steady state using a Taylor series:

dx/dt ≈ J_x Δx + J_u Δu

where J_x = ∂f/∂x and J_u = ∂f/∂u are Jacobian matrices evaluated at the operating point. Taking Laplace transforms gives the transfer function G(s) = Y(s)/U(s).

- First-order system: G(s) = K/(τs + 1) - the classic tank and thermometer response.
- Second-order system: G(s) = K/(τ²s² + 2ζτs + 1), with damping ratio ζ and gain K = ω_n².
- Step response of a first-order system: y(t) = K(1 - e^(-t/τ)); a step of size A gives the new steady state A·K after about 5τ.

**Exam tip:** linearisation is valid only near the operating point; be able to compute the Jacobian for simple kinetic models.

## Stability analysis
For a linear system dx/dt = A x, stability is set by the eigenvalues of A.

- All eigenvalues with negative real parts → asymptotically stable (decay to the steady state).
- Any eigenvalue with a positive real part → unstable.
- Pure imaginary eigenvalues → marginally stable or oscillatory.

For first-order ODE systems, stability of a steady state can be checked by the Jacobian at that point. For a CSTR with exothermic reaction, multiple steady states and ignition/extinction behaviour can occur - a classic nonlinear phenomenon.

## Common process examples
- **Tank level:** integrating behaviour, first-order if outflow is gravity-driven (√h).
- **Heat exchanger (well-mixed):** first-order temperature response to inlet changes.
- **Isothermal CSTR with consecutive reactions:** coupled concentration ODEs.
- **Bioreactor:** Monod kinetics dX/dt = μ(S)X - DX, dS/dt = D(S_0 - S) - μ(S)X/Y.
- **Mixing tank with recycle:** dynamics depend on recycle ratio.

## Solving ODE models numerically
The numerical methods are developed in Module 4; here note what the model needs:

- Initial conditions for every dynamic state.
- Consistent steady-state values for the algebraic variables.
- Scaling of variables to improve numerical behaviour (concentrations, temperatures differ hugely in magnitude).

## Quick self-check
1. **What is the steady-state conversion in a first-order CSTR?** Answer: c_A/c_A0 = 1/(1 + kτ).
2. **Why linearise a model?** Answer: to apply linear analysis and control design near a chosen operating point.
3. **When is a steady state asymptotically stable?** Answer: when all eigenvalues of the Jacobian at that point have negative real parts.
