# OPTIMIZATION TECHNIQUES (EC363) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys modern, nature-inspired optimization methods: genetic algorithms, fuzzy systems and neural-network-based optimization. Emphasis is on concepts, operators and simple hand-calculation rather than code.

## Introduction to Genetic Algorithms
A GA mimics natural selection over a population of candidate solutions encoded as strings (chromosomes).
- Representation: binary or real-valued strings; each string is decoded to a solution and scored by a fitness function.
- Population-based and stochastic: many points are searched in parallel, which helps escape local optima.
- Iteration: evaluate fitness, select parents, recombine, mutate, replace, repeat until a termination criterion.
- Strengths: derivative-free, works on discontinuous/non-convex problems; weaknesses: no optimality guarantee, parameter tuning needed.
- **Exam tip:** know one full generation worked by hand on a small binary population.

## GA Operators: Reproduction, Crossover, Mutation
- Reproduction (selection): fitter strings get more copies - roulette-wheel selection gives probability p_i = f_i / Σf_j; tournament and rank selection are alternatives.
- Crossover: combine parts of two parents, e.g. single-point crossover swaps tails after a random cut point; two-point and uniform crossover are variants.
- Mutation: flip a randomly chosen bit (or perturb a real value) with small probability, restoring lost information and maintaining diversity.
- Elitism copies the best solution unchanged to the next generation.
- **Exam tip:** for roulette wheel, compute cumulative fitness intervals and map the random number to a parent.

## Introduction to Fuzzy Logic
Fuzzy logic handles vagueness by allowing partial membership instead of crisp true/false.
- A fuzzy set A on universe X is defined by μ_A: X → [0,1].
- Unlike Boolean sets, an element can belong partly, e.g. μ_hot(30°C) = 0.7.
- A fuzzy system consists of fuzzification, a rule base (IF-THEN), inference and defuzzification.

## Fuzzy Sets, Membership Functions and Operations
Common membership shapes: triangular, trapezoidal, Gaussian, sigmoidal.
- Union: μ_{A∪B}(x) = max(μ_A(x), μ_B(x)).
- Intersection: μ_{A∩B}(x) = min(μ_A(x), μ_B(x)).
- Complement: μ_{Ā}(x) = 1 − μ_A(x).
- Additional operators: algebraic product (μ_A·μ_B), algebraic sum (μ_A + μ_B − μ_A·μ_B), concentration/dilation.
- **Exam tip:** sketch the membership functions before applying max/min operations.

## Optimization of Fuzzy Systems
Optimization can tune a fuzzy system's parameters (membership-function shape/position, rule set) using search or learning methods.
- The design task is choosing variables, membership functions and rules to optimize a performance index.
- GA or gradient methods can adjust parameters when the objective is non-differentiable.
- Defuzzification (e.g. centroid method) converts the fuzzy output to a crisp decision.

## Basics of Neural Network Based Optimization
Artificial neural networks (ANNs) can act as optimizers or surrogate models.
- A neuron computes y = φ(Σ w_i x_i + b), where φ is a nonlinear activation and w, b adjustable parameters.
- Hopfield networks minimize an energy function E = −½ ΣΣ w_ij x_i x_j − Σ b_i x_i, so the network dynamics perform optimization.
- For supervised use, weights are decision variables trained by gradient descent (backpropagation): w ← w − η ∂E/∂w.
- **Exam tip:** link the Hopfield energy function to the objective plus penalty terms of a constrained problem.

## Quick self-check
1. What is the role of mutation in a GA? - It injects new genetic material to maintain diversity and avoid premature convergence.
2. Compute the union and intersection at x when μ_A = 0.4 and μ_B = 0.7. - Union 0.7; intersection 0.4.
3. Why can neural networks perform optimization? - Recurrent networks such as Hopfield nets evolve to minimize an energy function that encodes the objective.
