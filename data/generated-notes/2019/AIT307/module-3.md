# Introduction to Artificial Intelligence (AIT307) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers knowledge representation and reasoning: logic, semantic networks, frames, rule-based systems and constraint propagation, followed by probabilistic and Dempster–Shafer reasoning under uncertainty and their applications.

## Knowledge Representation Techniques
- Knowledge representation (KR) encodes facts and rules about the world in a form a machine can reason over.
- Desirable properties: representational adequacy, inferential adequacy, inferential efficiency and acquisitional efficiency.
- Main schemes: logic, semantic networks, frames, production rules and ontologies.

## Predicate Logic and Logic Programming
- Predicate logic uses objects, predicates, variables and the quantifiers ∀ and ∃; it has syntax, semantics and inference rules.
- First-order logic extends propositional logic with objects and relations.
- Logic programming (Prolog) uses facts, rules and queries, restricted to Horn clauses, with unification and resolution and usually backward chaining.
- Example: `ancestor(X,Y) :- parent(X,Y).` and `ancestor(X,Y) :- parent(X,Z), ancestor(Z,Y).`

## Semantic Networks, Frames and Inheritance
- Semantic networks: nodes are concepts or objects and labelled links (IS-A, HAS-A) relate them; properties are inherited along IS-A links.
- Frames: structured records with slots and slot values or defaults, good for stereotyped knowledge.
- Inheritance: subconcepts receive properties from superconcepts; exceptions require overrides.
- Strengths: intuitive and structured. Weaknesses: ambiguous link semantics and no formal inference without extra machinery.

## Rule-Based Systems and Constraint Propagation
- Rule-based systems hold IF–THEN rules in a knowledge base, facts in working memory and an inference engine (forward or backward chaining).
- Conflict resolution decides which matching rule fires (priority, recency, specificity).
- Constraint propagation narrows variable domains using constraints (map colouring, Sudoku); arc consistency removes unsupported values and is combined with backtracking search.

## Probability Basics and Bayesian Reasoning
- Probability quantifies uncertainty: sample space, events, axioms and conditional probability P(A|B) = P(A∧B)/P(B).
- Bayes' theorem: P(A|B) = P(B|A)·P(A)/P(B) — prior, likelihood and posterior.
- Bayesian networks are directed acyclic graphs of random variables with conditional probability tables, encoding independence compactly.
- Applications: diagnosis, spam filtering and risk assessment.

## Dempster–Shafer Theory
- Dempster–Shafer belief functions manage uncertainty over sets of possibilities: mass m(A), belief Bel(A) and plausibility Pl(A).
- They represent ignorance explicitly through the belief interval [Bel, Pl].
- Dempster's combination rule fuses independent evidence; normalization can be contentious when evidence conflicts.
- Compared with probability, the assumptions are weaker but the method is more complex and sometimes counterintuitive.

## Applications of Reasoning Under Uncertainty in AI
- Medical diagnosis, fault detection, speech and vision, robot localization, recommendation and decision support.
- Method choice depends on the nature of the uncertainty, available data and the need for interpretability.

## Quick self-check
1. What is the difference between forward and backward chaining? Forward is data-driven from facts to conclusions; backward is goal-driven from a query to supporting facts.
2. What does a Bayesian network compactly encode? The joint distribution through conditional probability tables and conditional independences.
3. What does the belief interval [Bel, Pl] express? The lower and upper bounds on the probability of a proposition, with the gap representing ignorance.
