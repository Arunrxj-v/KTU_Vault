# Introduction to Artificial Intelligence (AIT307) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers learning from observations (inductive learning, decision trees, explanation-based learning, statistical and reinforcement learning) and expert systems, including their structure, knowledge engineering, societal impacts and reasoning techniques.

## Inductive Learning and Decision Trees
- Inductive learning generalizes from examples: given (x, f(x)) pairs, it learns an approximation h ≈ f.
- A decision tree has internal nodes testing attributes, branches for attribute values and leaves giving classifications.
- ID3 selects attributes by information gain: entropy H(S) = −Σ p_i log2 p_i.
- Practical issues: overfitting, pruning, continuous attributes and missing values.

## Explanation-Based Learning
- EBL uses a domain theory plus a single example to explain why it is a goal instance, then generalizes the explanation into a reusable rule.
- Steps: explain, analyse (generalize) and refine.
- It learns from one example but needs a strong, correct prior theory and does not handle noisy data well.
- Contrast with inductive learning: EBL is explanation-driven and deductive, while inductive learning is data-driven.

## Statistical Learning Methods and Reinforcement Learning
- Statistical learning includes naive Bayes, k-nearest neighbours, decision trees, SVMs and neural networks; learning is largely parameter estimation from data.
- Reinforcement learning (RL): an agent learns by interacting and receiving rewards, formalized as a Markov decision process (S, A, T, R, γ).
- Q-learning update: Q(s,a) ← Q(s,a) + α[r + γ·max Q(s′,a′) − Q(s,a)]; value iteration is a model-based alternative.
- Exploration vs exploitation is handled by strategies such as ε-greedy.
- Applications: games, robotics and control.

## Expert Systems: Introduction and Structure
- An expert system emulates a human expert's decision-making in a narrow domain.
- Structure: knowledge base, inference engine, working memory, explanation facility, knowledge acquisition module and user interface.
- Characteristics: heuristic symbolic knowledge, explanations and high performance within a narrow domain.
- Examples: MYCIN (medical diagnosis), DENDRAL (chemistry) and XCON (configuration).

## Knowledge Engineering and Acquisition
- Knowledge engineering: acquisition → representation → validation → maintenance.
- Acquisition from experts via interviews, protocols and observation, or from documents, cases and automated learning.
- The main bottleneck is eliciting and keeping knowledge consistent; documentation and validation are essential.

## Societal Impacts and Ethical Considerations
- Benefits: assistance, efficiency and accessibility; risks: bias, privacy loss, job displacement, misuse, unclear accountability and opacity.
- Ethical principles: fairness, transparency, human oversight, safety, informed consent and privacy.
- Responsible deployment needs regulation and auditability, especially for expert-system advice.

## Reasoning Techniques in Expert Systems
- Rule-based: IF–THEN rules with forward chaining (data-driven) or backward chaining (goal-driven).
- Frame-based: structured slots and inheritance for stereotyped knowledge.
- Model-based: simulates the behaviour of a device or process, often for diagnosis.
- Case-based: retrieves similar past cases, adapts their solutions and retains new cases.
- Handling uncertainty: certainty factors (as in MYCIN), Bayesian methods, Dempster–Shafer and fuzzy logic, used to combine evidence and represent unknowns.

## Quick self-check
1. Which measure does ID3 use to choose attributes? Information gain.
2. What is the Q-learning update? Q(s,a) ← Q(s,a) + α[r + γ·max Q(s′,a′) − Q(s,a)].
3. Name the core components of an expert system. Knowledge base, inference engine and working memory (plus explanation, acquisition and user interface).
