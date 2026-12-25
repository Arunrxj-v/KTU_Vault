# Research Methodology (MR468) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

After data collection comes analysis: building a model, simulating it and interpreting the results. This module explains mathematical modelling, the simulation process, the significance of graphical simulation, and the necessity and techniques of interpretation.

## Mathematical modelling

A mathematical model expresses a system's relationships in equations, constraints and parameters. Steps:

1. Define the real system and its purpose.
2. Identify variables (inputs, states, outputs) and assumptions.
3. Formulate equations (algebraic, differential, statistical, optimisation).
4. Estimate parameters from data.
5. Solve or simulate.
6. Validate against observations; refine.

Common types: deterministic vs stochastic, static vs dynamic, linear vs non-linear, continuous vs discrete. Models make assumptions explicit, allow cheap experimentation and can predict behaviour, but a model is only as good as its assumptions.

**Past KTU question:** What do you mean by mathematical modelling and simulation? Illustrate the importance of mathematical modelling.

## Simulation

Simulation imitates the operation of a system over time using a model. The process in model-based simulation:

1. System definition and objectives.
2. Model construction (conceptual and mathematical).
3. Data collection and parameter estimation.
4. Implement the simulation (discrete-event, continuous, Monte Carlo).
5. Verify the model (is it implemented correctly?) and validate it (does it represent the real system?).
6. Design and run experiments with controlled inputs.
7. Analyse output and re-run scenarios.

Significance: simulation studies systems that are too costly, dangerous, slow or impossible to experiment on directly (traffic, epidemics, manufacturing lines, weather). It supports "what-if" analysis but gives no closed-form insight and can hide errors in the model.

**Past KTU questions:** Enumerate the process in model-based simulation; mention the significance of simulation models.

## Graph simulation

Graphical simulation displays system behaviour visually: time-history plots, animated processes, state diagrams, block diagrams. Its significance:

- Makes complex behaviour intuitive.
- Helps validate the model quickly (visual anomalies reveal errors).
- Supports communication with non-specialists.
- Enables interactive what-if exploration.

A graph is only a representation: a smooth curve does not prove the model correct, so visual output must be combined with statistical checks.

**Past KTU question:** Explain the significance of graph simulation.

## Interpretation

Interpretation is the step in which the researcher extracts meaning from analysed data: why do the numbers look as they do, what do they imply for the hypotheses, and what limits apply?

**Why it is necessary:**

- Raw results are not knowledge; they need contextual explanation.
- It connects findings to theory and to practical decisions.
- It identifies limitations and alternative explanations.
- It guides future research.

**Techniques of interpretation:**

- Comparing with theory and prior studies.
- Triangulating multiple data sources or methods.
- Testing alternative explanations and checking confounders.
- Attending to statistical significance, effect size and confidence intervals.
- Contextual and qualitative analysis of themes.
- Sensitivity analysis of assumptions.

Interpretation must be honest: avoid over-claiming, distinguish significance from importance, and report uncertainty. In short, analysis computes, interpretation explains.

**Past KTU questions:** Why is interpretation necessary in the research process? What are the different techniques of interpretation? List the different techniques used to interpret data.

## Quick self-check

1. **What is the difference between verification and validation in simulation?** Verification checks the model is built correctly; validation checks it represents the real system.
2. **Give one advantage and one limitation of simulation.** Safe, cheap experimentation vs reliance on a possibly wrong model.
3. **Why is interpretation needed after analysis?** To explain meaning, check alternatives, connect to theory and state limits.
