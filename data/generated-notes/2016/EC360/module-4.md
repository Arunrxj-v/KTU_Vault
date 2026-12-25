# Soft Computing (EC360) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces genetic algorithms - concepts, operators and stopping conditions - along with rank/rank-space methods and AI search, and closes with hybrid systems that combine neural networks, fuzzy logic and genetic algorithms.

## Concepts of genetic algorithms
- A GA is a population-based stochastic search inspired by natural selection: `survival of the fittest`.
- Components: a **coding** of solutions (chromosomes), a **fitness function**, a population, and operators (selection, crossover, mutation).
- Candidates are evaluated in parallel; fitter individuals pass their genes to the next generation.
- Advantages: derivative-free, global search, handles discrete/combinatorial problems; drawbacks: tuning of parameters, no guarantee of optimum.

## Operators in genetic algorithms
- **Coding:** binary, integer/real, permutation. Binary is classic: a chromosome is a bit string.
- **Selection:** roulette wheel (probability proportional to fitness), tournament, rank selection. It copies fitter chromosomes into the mating pool.
- **Crossover:** single-point, two-point, uniform; combines parents to produce offspring with probability `pc`.
- **Mutation:** flips bits or perturbs genes with small probability `pm`, maintaining diversity and preventing premature convergence.
- **Elitism:** carry the best chromosome unchanged to the next generation.
- **Exam tip:** work one generation by hand on a small binary population - a standard numerical question.

## Stopping conditions
- A fixed number of generations, a fitness threshold, no improvement over several generations (stagnation), or a time limit.
- **Exam tip:** mention diversity collapse as the reason for a stagnation criterion.

## Rank method and rank-space method
- **Rank method:** individuals are sorted by fitness and assigned selection probability based on rank rather than raw fitness - avoids domination by a few super-fit individuals.
- **Rank-space method:** the population is divided into ranks/spaces (sub-groups by fitness); search effort is allocated per rank, with higher ranks getting more exploitation and lower ranks more exploration.
- These are search-space management techniques, related to the GA-based AI search algorithm.
- **Exam tip:** keep the definitions short and contrast them with roulette-wheel selection.

## Neuro-fuzzy hybrid systems
- Combine the learning capability of ANN with the interpretability of fuzzy logic.
- Architecture example: ANFIS - a Sugeno-type fuzzy system implemented as a five-layer network (fuzzification, rule firing, normalization, consequent, output).
- Training adjusts membership-function parameters (gradient descent) and rules (least squares).
- Applications: control, prediction, classification.

## Genetic-neuro hybrid systems
- GA optimizes neural network weights, architectures or learning parameters; the network supplies the fitness evaluation.
- GA can escape local minima where backpropagation gets stuck.
- Another pattern: neural network guides GA operators or fitness approximation.

## Integration of neural networks, fuzzy logic and genetic algorithms
- **Fuzzy-GA:** GA tunes membership functions and rule sets.
- **Neuro-GA:** GA evolves network structure/weights.
- **Neuro-fuzzy:** NN learns the fuzzy system from data.
- Full integration: hybrid intelligent systems for control, decision support and optimization.
- **Exam tip:** a small table "pair → what each contributes" covers most questions.

## Quick self-check
1. Name the four main GA operators/components. - Coding, selection, crossover, mutation.
2. Why is rank selection preferred to roulette wheel sometimes? - It avoids premature convergence caused by dominant individuals.
3. What does ANFIS combine? - A Sugeno fuzzy inference system trained like a neural network.
