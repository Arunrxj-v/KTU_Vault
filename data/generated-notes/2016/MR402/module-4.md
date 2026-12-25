# Soft Computing Techniques (MR402) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Evolutionary computation searches for good solutions by mimicking natural selection, while simulated annealing mimics the slow cooling of a metal. This module covers the structure of genetic algorithms, their crossover operators and advantages, and the steps of simulated annealing.

## Genetic algorithm fundamentals

A genetic algorithm (GA) maintains a population of candidate solutions, each encoded as a chromosome (often a binary string).

1. **Initialisation:** create a random population.
2. **Evaluation:** compute fitness for each individual.
3. **Selection:** favour fitter individuals (roulette wheel, tournament, rank).
4. **Crossover:** recombine pairs to create offspring.
5. **Mutation:** flip bits or perturb genes to maintain diversity.
6. **Replacement:** form the next generation; repeat until convergence.

**Advantages:** they work on noisy, non-differentiable and multi-modal landscapes, search many points in parallel, need only fitness values, and combine good partial solutions across a population. **Limitations:** no guarantee of optimality, sensitive parameter tuning and high computational cost.

**Past KTU question:** Point out the advantages of using a genetic algorithm.

## Crossover techniques

Crossover is the main exploration operator.

- **Single-point:** cut at one position; swap tails. With parents $P_1 = 10110$ and $P_2 = 01011$, cutting after position 2 gives offspring $10011$ and $01110$.
- **Two-point:** swap the segment between two cut points.
- **Uniform:** each gene is taken from either parent with probability 0.5.
- **Arithmetic:** for real-valued chromosomes, $O = \alpha P_1 + (1-\alpha)P_2$.

Crossover exploits building blocks (schemata); mutation prevents premature convergence.

**Past KTU question:** What are the crossover techniques used in genetic algorithms? Explain with examples.

## Colour recipe prediction with a GA

Colour recipe prediction maps a target colour (e.g. a spectral reflectance or an $L^*a^*b^*$ value) to pigment concentrations. A GA can search the concentration space by encoding each recipe as a chromosome, scoring it by the colour difference $\Delta E$ between predicted and target spectra (often via a Kubelka-Munk model or a trained network), and evolving better recipes through selection and arithmetic crossover. This handles non-linear pigment interactions and multiple objectives (colour accuracy, cost, metamerism).

**Past KTU question:** Explain how colour recipe prediction is proposed by applying a genetic algorithm.

## Simulated annealing

Simulated annealing (SA) is inspired by annealing in metallurgy: at high temperature atoms rearrange freely, and slow cooling lets them settle into a low-energy state.

**Basic steps:**

1. Initialise a solution $s$ and a high temperature $T$.
2. Generate a random neighbour $s'$.
3. Compute $\Delta E = E(s') - E(s)$.
4. If $\Delta E < 0$, accept $s'$; otherwise accept with probability $e^{-\Delta E / T}$ (Metropolis criterion).
5. Reduce $T$ according to a cooling schedule ($T \leftarrow \alpha T$, $\alpha$ typically 0.8-0.99).
6. Repeat until equilibrium or a stopping criterion.

Because it can accept worse solutions early, SA escapes local minima; with a sufficiently slow cooling schedule it converges toward a global optimum in probability.

**Past KTU question:** What are the basic steps involved in the simulated annealing method?

## Quick self-check

1. **Which operator introduces new genetic material?** Mutation.
2. **Why does simulated annealing accept worse solutions?** The Metropolis criterion allows uphill moves at high temperature, helping escape local minima.
3. **What does a GA chromosome represent for colour prediction?** A candidate set of pigment concentrations (a recipe).
