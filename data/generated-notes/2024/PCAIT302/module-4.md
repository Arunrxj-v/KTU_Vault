# Foundations of Artificial Intelligence (PCAIT302) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers knowledge representation and reasoning: knowledge-based agents and the Wumpus world, propositional logic, first-order logic (syntax, semantics, knowledge engineering, inference), unification and lifting, and forward/backward chaining.

## Knowledge-based agents and the Wumpus world
A knowledge-based agent has a knowledge base (KB) of sentences and performs TELL, ASK and inference.
- The Wumpus world: a grid cave with a wumpus, pits and gold; percepts are breeze (pit adjacent), stench (wumpus adjacent), glitter and bump.
- The agent reasons about what it has perceived to deduce safe squares - a classic demonstration of inference and uncertainty.

## Propositional logic
- Syntax: atomic propositions and sentences built with ¬, ∧, ∨, ⇒, ⇔.
- Semantics: truth tables assign truth to each sentence under a model.
- Key notions: validity (tautology), satisfiability, logical equivalence, entailment (KB ⊨ α means α is true in every model of KB).
- Inference rules: modus ponens, and-elimination, resolution; proof by refutation with resolution is complete.
- Limits: cannot express relations, objects or quantification compactly.

## First-order logic: syntax and semantics
- A model contains objects, relations and functions in a domain.
- Syntax: terms (constants, variables, functions) and atomic sentences (predicates applied to terms), combined with connectives and quantifiers.
- ∀x (universal) and ∃x (existential) quantify over objects.
- Semantics: an atomic sentence is true if its objects are in the relation; quantified sentences are evaluated over the domain.
- Using FOL: represent facts and rules - e.g. ∀x (Lion(x) ⇒ Fierce(x)).

## Knowledge engineering in FOL and inference
Knowledge engineering: identify the task, acquire domain knowledge, decide on a vocabulary, encode general rules, encode specific instances, query and debug.
- Inference in FOL: ground the KB and apply propositional inference, or use lifted inference with unification.
- Propositional vs first-order inference: propositional inference treats each proposition as independent and can be exponential in propositions; FOL reasoning generalises rules over objects, but requires unification and is semi-decidable.

## Unification and lifting
- Unification finds a substitution that makes two expressions identical, e.g. unify(Knows(John, x), Knows(John, Mary)) gives {x/Mary}.
- Most general unifier (MGU) is preferred.
- Lifting: a generalized inference rule applies to whole classes of facts at once, e.g. generalized modus ponens with unification.

## Forward and backward chaining
- Forward chaining (data driven): start from known facts and fire rules whose premises are satisfied until the query is derived; efficient for many facts, used in production systems and Datalog.
- Backward chaining (goal driven): start from the query and work back through rules that could conclude it; used in Prolog and expert systems, and suits a small set of goals.

## Quick self-check
1. What does KB ⊨ α mean? - α is true in every model in which KB is true.
2. Give the MGU of P(x) and P(A). - {x/A}.
3. Which chaining is goal-driven? - Backward chaining.
