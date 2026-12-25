# Introduction to AI and ML (PECCT413) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module lays the foundation of artificial intelligence and machine learning. It covers the history and applications of AI, the idea of intelligent agents, classical problem solving through search, and knowledge representation with logic. It closes with the machine learning pipeline, data preprocessing and gradient descent.

## History and applications of AI
AI is the branch of computer science that builds systems able to perceive, reason, learn and act.

- The field evolved from symbolic AI (logic and search), through expert systems, to today's data-driven machine learning.
- Applications include speech assistants, recommendation systems, medical diagnosis, autonomous vehicles and fraud detection.
- AI differs from ordinary automation because behaviour adapts to unseen inputs instead of following fixed rules.

**Exam tip:** Contrast the symbolic (rule-based) and connectionist (learning-based) approaches in one line each.

## Intelligent agents
An agent perceives its environment through sensors and acts on it through actuators.

- A rational agent chooses actions that maximise its expected performance measure.
- Main types: simple reflex, model-based reflex, goal-based and utility-based agents.
- Learning agents add a critic and a learning element that improve performance over time.
- Environments are described as observable, deterministic, episodic, static or dynamic; PEAS = Performance, Environment, Actuators, Sensors.

**Exam tip:** Draw the agent–environment diagram and give the PEAS description for a self-driving car.

## Problem solving and search
A problem is defined by an initial state, actions, transition model, goal test and path cost.

- Uninformed search: BFS (complete, optimal for unit cost), DFS (memory-light, not optimal), uniform-cost search (optimal for general costs).
- Informed search uses a heuristic h(n): greedy best-first minimises h(n); A* minimises f(n) = g(n) + h(n).
- A* is complete and optimal when h is admissible (never overestimates) and consistent.
- Iterative deepening combines DFS's low memory with BFS-like completeness.

**Exam tip:** Compare time and space complexity of BFS, DFS and A* in a table; A* is the most frequently asked algorithm.

## Knowledge representation and reasoning
Knowledge representation stores facts in a form a machine can reason over.

- Propositional logic: statements joined by connectives (¬, ∧, ∨, →, ↔); inference by truth tables or resolution.
- First-order logic (FOL) adds objects, predicates, functions and quantifiers (∀, ∃), giving far greater expressiveness.
- Modus ponens: from P and P → Q, derive Q.
- Reasoning systems include rule-based engines, theorem provers and semantic networks; resolution refutation proves a query by showing its negation is unsatisfiable.

**Exam tip:** Convert a sentence to FOL and then to clausal form using Skolemisation.

## Introduction to machine learning
ML improves performance P on task T with experience E rather than being explicitly programmed.

- Supervised learning uses labelled pairs (x, y); unsupervised learning finds structure in unlabelled data; reinforcement learning learns from reward.
- Pipeline: data collection → cleaning and preprocessing → feature engineering → training → validation/testing → deployment.
- Training data fit the model, validation data tune hyperparameters, and test data give an unbiased final estimate.
- Preprocessing handles missing values, encodes categorical features, scales variables and splits the data.

**Exam tip:** Explain the difference between parameters and hyperparameters, and never call the test set a validation set.

## Gradient descent
Gradient descent minimises a loss J(θ) by stepping opposite to its gradient:

θ := θ − α · ∂J/∂θ

where α is the learning rate.

- Batch, stochastic (SGD) and mini-batch variants differ in how many samples estimate the gradient.
- A small α converges slowly; a large α can overshoot or diverge.
- Convex losses converge to the global minimum; neural-network losses may have local minima and saddle points.

**Exam tip:** Write the update rule and explain the effect of the learning rate.

## Quick self-check
1. What does PEAS stand for? One-line: Performance measure, Environment, Actuators, Sensors.
2. Why is A* optimal? One-line: With an admissible heuristic it never expands a path whose f-value exceeds the true optimal cost.
3. Supervised vs unsupervised learning? One-line: Supervised uses labelled targets; unsupervised discovers structure in unlabelled data.
