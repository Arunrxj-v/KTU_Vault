# Process Modeling and Simulation (CH467) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the numerical tools that turn process models into simulations: marching methods for ODEs, finite differences for PDEs, and the concepts of accuracy, stability and stiffness that decide whether a method can be trusted.

## Numerical solution of ODEs
Given dy/dt = f(t, y), y(t₀) = y₀, the solution is advanced in time steps h.

- **Euler method:** y_{n+1} = y_n + h f(t_n, y_n). First-order accurate, simple, but needs small h.
- **Heun / modified Euler:** predictor-corrector, second-order accurate.
- **Fourth-order Runge-Kutta (RK4):** k₁ = f(t_n, y_n), k₂ = f(t_n + h/2, y_n + h k₁/2), k₃ = f(t_n + h/2, y_n + h k₂/2), k₄ = f(t_n + h, y_n + h k₃), y_{n+1} = y_n + h(k₁ + 2k₂ + 2k₃ + k₄)/6. Fourth-order accuracy with good stability - the workhorse.
- **Implicit methods (backward Euler, Crank-Nicolson):** require solving algebraic equations each step but are stable for stiff systems.

**Exam tip:** the local truncation error of Euler is O(h²) and the global error O(h); RK4 has global error O(h⁴).

## Stability and stiffness
Stability concerns how errors grow from step to step. For the test equation dy/dt = λy, stability depends on the product λh.

- Euler is stable only for |1 + λh| ≤ 1 - a severe restriction for fast decaying modes.
- A-stable implicit methods (backward Euler, Crank-Nicolson) remain stable for any h with Re λ < 0.
- A **stiff** system has widely separated eigenvalues (fast and slow modes) - e.g. reactors with fast reaction and slow thermal dynamics. Explicit methods then need tiny steps; implicit solvers (or specialised libraries) are far more efficient.

## Numerical solution of PDEs
- **Finite differences:** replace derivatives by difference approximations - u_x ≈ (u_{i+1} - u_{i-1})/2Δx, u_xx ≈ (u_{i+1} - 2u_i + u_{i-1})/Δx².
- **Explicit scheme (parabolic):** u_i^{n+1} = u_i^n + αΔt/Δx² (u_{i+1}^n - 2u_i^n + u_{i-1}^n). Stable only if the Courant-Friedrichs-Lewy condition αΔt/Δx² ≤ 1/2 holds.
- **Implicit scheme (Crank-Nicolson):** unconditionally stable; requires solving a tridiagonal system each step.
- **Method of lines:** discretise space, keep time continuous, then use an ODE solver.
- **Finite volume and finite element methods** are used for complex geometries and conservation-friendly formulations.

**Exam tip:** halving Δx quadruples the number of nodes in 1-D and multiplies the explicit time-step cost - grid choice is a trade-off between accuracy and effort.

## Simulation workflow and software
1. Build the model and specify parameters, inputs and initial conditions.
2. Check degrees of freedom and consistent initial values.
3. Choose the solver and tolerances; run a mesh/step refinement study.
4. Solution verification: compare with analytical solutions for simplified cases.
5. Validation: compare with plant or experimental data.
6. Use the result for design, optimisation or training.

Typical tools: MATLAB/Simulink, Python (SciPy), gPROMS, Aspen Plus, HYSYS, COMSOL. Commercial steady-state simulators solve flowsheets; dynamic simulators add time-dependent models for control studies.

## Common pitfalls
- Inconsistent units (mol vs kmol, °C vs K, mass vs molar flow).
- Non-convergence due to bad initial guesses.
- Unstable explicit steps due to a stiff model.
- Overfitting a model to noisy data.
- Ignoring thermodynamic consistency.

## Quick self-check
1. **Write the Euler update formula.** Answer: y_{n+1} = y_n + h f(t_n, y_n).
2. **What is a stiff ODE system?** Answer: one containing both very fast and very slow modes, so explicit methods need impractically small steps.
3. **What is the CFL stability condition for the explicit 1-D heat equation?** Answer: αΔt/Δx² ≤ 1/2.
