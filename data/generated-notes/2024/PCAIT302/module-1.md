# Foundations of Artificial Intelligence (PCAIT302) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces artificial intelligence: its definition, foundations, history and applications, then the agent concept - agents and environments, rationality, the nature of environments and the structure of agents.

## AI: definition, foundations and history
AI is the study and engineering of agents that perceive their environment and act to achieve goals - the "rational agent" view. It is also described as making computers do tasks that currently require human intelligence.
- Foundations: philosophy (mind and knowledge), mathematics (logic, probability, computability), economics (decisions, utility), neuroscience, psychology, linguistics, computer engineering and control theory.
- History: gestation in the 1940s-50s (McCulloch-Pitts neuron, Turing test), birth 1956 (Dartmouth), early enthusiasm and the "great expectations", knowledge-based systems in the 1970s-80s, the probabilistic and machine-learning turn, and today's data-driven deep learning.
- Applications: game playing, natural language processing, speech recognition, computer vision, robotics, medical diagnosis, planning and recommendation systems.

**Exam tip:** Keep a short timeline with 3-4 milestones rather than a long list.

## Agents and environments
An agent perceives through sensors and acts through actuators.
- Agent function maps percept sequences to actions; the agent program implements it.
- The performance measure defines success, the environment is the world it acts in, and actuators and sensors connect it to that world.
- Rationality: a rational agent chooses the action expected to maximise the performance measure, given the percept sequence and built-in knowledge - it does the "right thing", subject to what it can perceive and know.
- Omniscience (knowing the actual outcome) differs from rationality (expected best action).

## The nature of environments
Properties used to describe task environments:
- Fully observable vs partially observable.
- Deterministic vs stochastic (and strategic, when other agents matter).
- Episodic vs sequential.
- Static vs dynamic (semidynamic when only the agent's performance changes).
- Discrete vs continuous.
- Known vs unknown (the agent's knowledge of the environment's laws).
The hardest case, e.g. partially observable, stochastic, sequential, dynamic, continuous, is the most demanding. Example: chess is fully observable, deterministic, sequential, static, discrete; driving is partially observable, stochastic, dynamic and continuous.

## Structure of agents
- Simple reflex agents: condition-action rules based only on the current percept.
- Model-based reflex agents: keep internal state tracking the world.
- Goal-based agents: consider the future consequences of actions toward a goal.
- Utility-based agents: maximise expected utility when goals conflict or uncertainty exists.
- Learning agents: performance element plus critic, learning element and problem generator.
**Exam tip:** Classify a given scenario (e.g. self-driving car) by environment properties and justify each one.

## Quick self-check
1. Define a rational agent. - One that acts to maximise expected performance, given its percepts and knowledge.
2. Is chess episodic or sequential? - Sequential; each move affects the following ones.
3. Which agent keeps internal state? - A model-based reflex agent.
