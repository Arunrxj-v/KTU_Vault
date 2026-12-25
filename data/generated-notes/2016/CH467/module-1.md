# Process Modeling and Simulation (CH467) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces mathematical modelling of chemical processes: what a model is, the conservation and constitutive equations it is built from, the classification of models, and a disciplined procedure for developing and validating one.

## What a process model is
A process model is a set of mathematical relations that represents the behaviour of a process unit or plant. It is always an idealisation: it keeps the phenomena that matter for the intended use and discards the rest.

- **Purpose:** design, control, optimisation, operator training, safety analysis, scale-up.
- **Uses dictate fidelity:** a control model may be linear and simple; a design model needs nonlinearity and detail.
- **Ingredients:** conservation equations, transport and reaction rate laws, equilibrium relations, property correlations, and boundary/initial conditions.
- **Degrees of freedom:** the number of variables minus the number of independent equations tells you how many variables must be specified before the model can be solved.

**Exam tip:** always count variables and independent equations first; a model with the wrong degrees of freedom has no unique solution.

## Conservation equations
The core of every model is a balance on mass, component, energy or momentum over a control volume:

accumulation = input - output + generation

- Total mass: dm/dt = Σṁ_in - Σṁ_out (no generation for total mass).
- Component A: dn_A/dt = Σn_A,in - Σn_A,out + r_A V.
- Energy: dU/dt = Σṁ_in h_in - Σṁ_out h_out + Q + W.
- Momentum: used when pressure and velocity fields matter (pipe networks, flow control).

For a perfectly mixed control volume of constant volume, the balances become ordinary differential equations in the state variables. In distributed systems, balances are written on a differential element and yield partial differential equations.

## Constitutive and rate equations
Balances must be closed with rate and equilibrium laws:

- Reaction kinetics: r_A = k c_Aⁿ, Arrhenius k = k₀ e^(-E/RT).
- Phase equilibrium: Raoult's law, Henry's law, activity coefficients, vapour-liquid equilibrium.
- Transport rates: q = h A ΔT, N_A = k_c A Δc_A.
- Property correlations: density, enthalpy, viscosity as functions of T and composition.

Choosing the right rate law is often the hardest and most error-prone part of modelling.

## Classification of models
- **Lumped vs distributed:** lumped models ignore spatial variation (CSTR); distributed models keep it (plug-flow reactor, heat exchanger).
- **Steady-state vs dynamic:** algebraic equations vs differential equations with time.
- **Linear vs nonlinear:** linear models can be solved analytically; nonlinear ones need numerical methods.
- **Deterministic vs stochastic:** stochastic models include random variation.
- **Empirical vs mechanistic (phenomenological):** data-fitted black boxes vs models based on physics.

**Exam tip:** a CSTR is a lumped model and a plug-flow reactor is a distributed model - a favourite short question.

## Model development procedure
1. Define the problem, scope and required accuracy.
2. Draw the process and choose the control volumes.
3. State assumptions explicitly (well mixed, isothermal, constant volume, ideal gas, etc.).
4. Write the balances and insert the rate laws.
5. Determine degrees of freedom and specify inputs.
6. Solve analytically or numerically.
7. Validate against plant data; check trends and limiting cases.
8. Refine or simplify as needed.

## Quick self-check
1. **What is a lumped-parameter model?** Answer: one that assumes the variables are uniform over the whole volume, so spatial dependence is ignored.
2. **Write the component balance for a CSTR.** Answer: V dc_A/dt = F(c_A0 - c_A) + r_A V.
3. **How are degrees of freedom computed?** Answer: number of variables minus number of independent equations.
