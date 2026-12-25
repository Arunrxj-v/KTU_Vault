# Introduction to Artificial Intelligence (AIT307) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces artificial intelligence, its definitions, scope and historical milestones, and then develops the concept of an intelligent agent: rationality, environment types, agent structures and problem-solving agents.

## Introduction to AI and its History
- AI is the study of agents that perceive an environment and act to achieve goals; its scope includes reasoning, learning, perception, planning, natural language and robotics.
- Four classic definitions: thinking humanly, acting humanly (Turing test), thinking rationally and acting rationally; the rational-agent view dominates modern AI.
- Historical milestones: 1943 McCulloch–Pitts neuron; 1950 Turing test; 1956 Dartmouth workshop (where the term was coined); symbolic AI and expert systems; the "AI winters"; 1990s statistical machine learning; 2010s deep learning and large models.
- Modern emphasis is on building systems whose performance is measurable in real environments.

## Agents and Environments
- An agent is anything that perceives its environment through sensors and acts on it through actuators.
- Key terms: percept, percept sequence, agent function (maps percept sequences to actions) and agent program (the implementation).
- Environment types: fully vs partially observable, deterministic vs stochastic, episodic vs sequential, static vs dynamic, discrete vs continuous, single-agent vs multi-agent.
- The PEAS description specifies Performance measure, Environment, Actuators and Sensors.

## Rationality
- A rational agent acts to maximize its expected performance measure, given the percept sequence and its built-in knowledge.
- Rationality is not omniscience: it concerns expected success based on available information, not the actual outcome.
- The performance measure, prior knowledge, available actions and percept sequence together define the rational choice.

## Agent Structures: Simple Reflex, Model-Based, Goal-Based, Utility-Based
- Simple reflex agent: condition–action rules on the current percept; works only when the environment is fully observable.
- Model-based reflex agent: keeps an internal state and a transition model to cope with partial observability.
- Goal-based agent: chooses actions that lead to a goal, requiring search or planning.
- Utility-based agent: maximizes a utility function, handling trade-offs and uncertainty.
- A learning agent adds a learning element and a critic so performance improves over time.

## Problem-Solving Agents and Problem Formulation
- A problem-solving agent decides what to do by finding a sequence of actions that reaches a goal.
- Formulation: initial state, actions or operators, transition model, goal test and path cost; a solution is a path from the initial state to a goal.
- The state space is the set of all reachable states; search algorithms explore it.
- Examples: the 8-puzzle, route finding, the water jug problem, missionaries and cannibals, and the vacuum world.
- Well-defined problems let algorithms be compared by completeness, optimality, time complexity and space complexity.

## Quick self-check
1. What is the rational-agent definition of AI? Acting to maximize expected performance in an environment, given percepts and knowledge.
2. Which agent keeps internal state for partial observability? The model-based reflex agent.
3. What are the five components of a problem formulation? Initial state, actions, transition model, goal test and path cost.
