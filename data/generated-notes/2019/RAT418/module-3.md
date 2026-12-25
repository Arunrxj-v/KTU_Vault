# Mechatronic System Design (RAT418) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats modelling as the bridge between a physical mechatronic system and its analysis. It compares mathematical, physical and empirical modelling methodologies, applies them to mechanical, electrical and control subsystems, and then introduces simulation tools such as MATLAB/Simulink and LabVIEW for predicting performance and behaviour.

## Modeling Methodologies
- **Mathematical (white-box)**: derived from physical laws - Newton's second law, Kirchhoff's laws - giving ODEs and transfer functions.
- **Physical modelling**: the system represented by idealised elements - mass, spring, damper, resistor, inductor, capacitor - often through bond graphs or physical-network software.
- **Empirical (black-box)**: a model identified from measured input-output data - step response, frequency response, system identification, regression.

Key points:
- Every model is an approximation valid in some operating range; choose the model order appropriate to the question.
- White-box models suit design; black-box models suit controller tuning.

## Modeling Mechanical Subsystems
For a mass-spring-damper: m d²x/dt² + c dx/dt + k x = F(t), so X(s)/F(s) = 1/(m s² + c s + k).

Key points:
- Natural frequency ωn = √(k/m); damping ratio ζ = c / (2√(km)).
- Rotational analogue: J θ'' + b θ' + k θ = T.
- Gear trains reflect inertia and torque: reflected inertia J_load / N².

**Exam tip:** write the governing equation first, then take Laplace transforms with zero initial conditions - most of the marks are in that step.

## Modeling Electrical Subsystems
- Series RLC: L di/dt + R i + (1/C)∫i dt = v(t), giving 1/(LC s² + RC s + 1).
- DC motor: back emf e = Ke ω, torque T = Kt i, electrical time constant L/R, mechanical time constant J/b.
- Motor transfer function Θ(s)/V(s) = Kt / { s[(Ls + R)(Js + b) + KtKe] }.

Key points:
- Kt and Ke are numerically equal in SI units.
- Armature inductance is often neglected because it is much faster than the mechanical time constant.

## Modeling Control Subsystems
- Plant + sensor + actuator + controller; block-diagram reduction (series, parallel, feedback).
- Closed-loop transfer function G/(1 + GH).
- PID controller: u = Kp e + Ki ∫e dt + Kd de/dt.
- Stability: poles in the left half plane; Routh-Hurwitz and Bode margins.

## Simulation Tools
- **MATLAB/Simulink**: block-diagram simulation, ODE solvers (ode45), Control Toolbox (`step`, `bode`, `root locus`), Simscape for physical systems.
- **LabVIEW**: graphical dataflow programming, real-time hardware I/O, instrument control and NI DAQ.
- Advantages: cheap, safe and fast iteration; control algorithms can be tested before hardware; supports hardware-in-the-loop.

Key points:
- Solver step size affects both accuracy and run time; stiff systems need implicit solvers (ode15s).
- Always validate the simulation against a measurement before trusting it.

**Exam tip:** mention validation - a simulation without an experimental check is only a hypothesis.

## Quick self-check
1. What is the natural frequency of a mass-spring system? - ωn = √(k/m).
2. Which model type is obtained from measured data? - The empirical (black-box) model.
3. Name two MATLAB functions for control analysis. - `step` and `bode` (also `lsim`, `rlocus`).
