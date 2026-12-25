# Process Modeling and Simulation (CH467) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module moves from a single-unit model to a whole process: flowsheet simulation, the two main architectures (sequential-modular and equation-oriented), steady-state versus dynamic simulation, convergence and optimisation, and how simulation supports design, operation and control.

## Process flowsheets and simulation
A flowsheet is a network of unit operations connected by streams. Simulation of a flowsheet requires:

- A library of unit-operation models (reactor, distillation, mixer, splitter, heat exchanger, compressor, pump).
- Thermodynamic property packages (ideal, Peng-Robinson, NRTL, UNIQUAC, etc.) chosen for the chemical system.
- A flowsheet structure defining what feeds what, plus recycle loops.
- Specifications: the known variables that fix the degrees of freedom.

**Exam tip:** the choice of property package can change results more than the choice of reactor model; always justify it by the chemical nature of the mixture (polar/nonpolar, pressure).

## Sequential-modular vs equation-oriented
**Sequential modular:** each unit is solved in turn, with product streams feeding downstream units. It is easy to build and has a small memory footprint, but recycles require iterative convergence (tear streams) and it is slow for tightly integrated plants.

**Equation-oriented:** all the model equations are assembled and solved simultaneously by a Newton-type method. It is fast for large integrated flowsheets and suited to optimisation, but needs good initial guesses and robust solvers.

- Both approaches must handle convergence of recycle loops.
- Convergence aids: successive substitution, Wegstein acceleration, Broyden methods, or direct Newton.

## Steady-state and dynamic simulation
- **Steady-state:** algebraic equations, used for material and energy balances, equipment sizing, pinch analysis, and design case studies.
- **Dynamic:** differential-algebraic equations (DAEs), used for startup/shutdown, controllability, relief sizing, and operator training.
- Dynamic models need holdups (levels, masses), pressure-flow relations and controller models.

## Design, optimisation and sensitivity
Simulation supports:

- **Sensitivity analysis:** vary one input at a time to see the effect on purity, conversion, duty.
- **Case studies:** different feed compositions, capacities, or ambient conditions.
- **Optimisation:** maximise profit or minimise energy, subject to purity and safety constraints. Sequential optimisers call the simulator repeatedly; equation-oriented optimisers solve the whole model with an objective.
- **Pinch analysis and heat integration:** minimise utility consumption.
- **Safety studies:** relief valve sizing, runaway reaction scenarios, HAZOP support.

## Model validation and trust
A simulation is only as good as its model and data:

- Compare with plant data at several operating points.
- Check mass and energy balances close.
- Examine whether key parameters are identifiable from available data.
- Report uncertainty; do not present one number as exact truth.

## Software landscape
Commercial steady-state flowsheet tools: Aspen Plus, HYSYS, PRO/II, ChemCAD. Dynamic: Aspen Dynamics, HYSYS Dynamics, Simulink. Open-source: DWSIM, OpenModelica. General numerical tools: MATLAB, Python (SciPy, CasADi).

**Exam tip:** be ready to name one commercial and one open-source simulator, and explain when a dynamic rather than steady-state model is required (startup, control, relief, batch).

## Quick self-check
1. **What is a tear stream?** Answer: a stream in a recycle loop whose composition/flow is assumed, so the flowsheet can be computed sequentially and the assumption iterated.
2. **Give one advantage of equation-oriented simulation.** Answer: it handles large integrated flowsheets and optimisation efficiently by solving all equations simultaneously.
3. **When is a dynamic simulation needed instead of a steady-state one?** Answer: for startup/shutdown, control design, relief sizing, batch operation or any time-dependent behaviour.
