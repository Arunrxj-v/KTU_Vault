# Soft Computing Techniques (MRT307) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Soft computing is the umbrella term for computing methods that tolerate imprecision, uncertainty and partial truth: neural networks, fuzzy systems, evolutionary computation and probabilistic reasoning. This module introduces the motivation for soft computing and the classical optimization tools (gradient-based descent, random search and the downhill simplex method) that reappear whenever a neural or fuzzy model has to be trained.

## Soft computing versus hard computing
Hard computing seeks exact solutions using binary logic, precise models and complete information, as in a conventional numerical algorithm that must terminate with a provably correct answer. Soft computing accepts approximate, inexact answers that are cheap to reach and robust to noisy data.

Key points:
- Hard computing relies on precision and certainty; soft computing exploits tolerance, learning and approximation.
- The main soft-computing constituents are artificial neural networks (ANN), fuzzy logic, genetic algorithms (evolutionary computation) and probabilistic reasoning.
- Soft-computing systems are usually data-driven: they improve with examples rather than with hand-coded rules.

**Exam tip:** be ready to contrast ANN (learning from data), fuzzy logic (reasoning with grades of membership) and GA (search by evolution) in a single table.

## Derivative-based optimization
When a model has a differentiable error function E(w), training means finding weights that minimize it. The simplest rule is gradient descent:

w(k+1) = w(k) - eta * grad E(w(k))

where eta is the learning rate.

Key points:
- The gradient points uphill; moving against it decreases E locally.
- Too small a learning rate converges slowly; too large a rate oscillates or diverges.
- The process stops at a local minimum or where the gradient is approximately zero.

**Past KTU question:** Explain in detail about gradient descent method.

The method of steepest descent is gradient descent with an optimized step: at each iteration the direction is d(k) = -grad E(w(k)) and the step length alpha(k) is chosen by a line search that minimizes E(w(k) + alpha*d(k)).

**Past KTU question:** Explain method of steepest descent.

**Exam tip:** state clearly that steepest descent differs from plain gradient descent only in the line search used to pick the step size.

## Random search
Random search samples candidate points from the search space and keeps the best one found. It needs no derivatives and can escape local minima, but convergence is slow in high dimensions. It is useful as a baseline and for non-differentiable objective functions.

**Past KTU question:** Explain about random search algorithm.

Simple algorithm:
1. Start from an initial point x.
2. Generate a random neighbour x'.
3. If f(x') < f(x), set x = x'.
4. Repeat until the evaluation budget is exhausted.

## Downhill simplex search
The downhill simplex (Nelder-Mead) method keeps a simplex of n+1 points in n dimensions and improves it by reflection, expansion, contraction and shrinkage, always replacing the worst vertex.

Key points:
- It is derivative-free and popular for low-dimensional optimization.
- Reflection moves the worst point through the centroid of the remaining points.
- It can terminate at a non-minimum point, so restarting from several initial simplices helps.

**Past KTU question:** Describe about downhill simplex search method.

**Exam tip:** list the four operations in order: reflection, expansion, contraction, shrinkage.

## Quick self-check
1. What is the update rule of gradient descent? Answer: w(k+1) = w(k) - eta * grad E(w(k)).
2. How does steepest descent choose its step? Answer: by a line search along the negative gradient.
3. Which operations does the Nelder-Mead simplex use? Answer: reflection, expansion, contraction and shrinkage.
