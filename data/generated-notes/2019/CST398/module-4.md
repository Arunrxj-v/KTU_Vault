# Theory of Computability and Complexity (CST398) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module defines the satisfiability problem, formalises polynomial-time reducibility, reviews the graph terminology needed later, and proves the foundational result of complexity theory: the Cook–Levin theorem, which shows that SAT is NP-complete.

## The satisfiability problem (SAT)
- A Boolean formula is built from variables, ¬, ∧, ∨ (and parentheses).
- It is satisfiable if some assignment of true/false to its variables makes it true.
- SAT = {⟨φ⟩ : φ is a satisfiable Boolean formula}.
- SAT ∈ NP: a satisfying assignment is a certificate checkable in linear time.
**Exam tip:** SAT is the "first" NP-complete problem – everything else reduces from it.

## Polynomial-time reducibility
- **A ≤p B:** there is a function f computable in polynomial time with x ∈ A ⇔ f(x) ∈ B.
- If A ≤p B and B ∈ P, then A ∈ P.
- Reduction is transitive: A ≤p B and B ≤p C implies A ≤p C.
- It is used to transfer hardness: if A is NP-hard and A ≤p B, then B is NP-hard.
**Exam tip:** Direction again: to prove B is hard, reduce a known hard problem A to B.

## Overview of graphs
- An undirected graph G = (V, E) has vertices and edges; a directed graph has ordered pairs.
- **Path:** a sequence of distinct vertices connected by edges. **Cycle:** a path returning to its start.
- **Clique:** a subset of vertices all pairwise adjacent.
- **Vertex cover:** a subset of vertices touching every edge.
- **Independent set:** a subset with no edges between its members.
- **Colouring:** assigning colours so adjacent vertices differ.
- These structures are the raw material of most NP-complete problems.

## NP-complete problems
- **NP-hard:** B is NP-hard if every A ∈ NP satisfies A ≤p B.
- **NP-complete:** B is NP-hard and B ∈ NP.
- If any NP-complete problem is in P, then P = NP – which is why proving one such problem easy would be a major result.
- Examples introduced here: SAT, 3SAT, CLIQUE, VERTEX-COVER, HAMILTONIAN-PATH.

## The Cook–Levin theorem
Statement: SAT is NP-complete.
Proof outline:
1. SAT ∈ NP (guess an assignment, check it).
2. Let A ∈ NP be decided by a nondeterministic TM M in time p(n). Build a Boolean formula φ_{M,w} that is satisfiable exactly when M accepts w.
3. The formula uses variables for the contents of each tape cell, the head position and the machine state at each time step 0…p(n).
4. Clauses enforce: a unique start configuration, legal transitions (one clause per possible local window), and acceptance at some point.
5. The tableau has O(p(n)²) cells, so the formula has polynomial size and is constructed in polynomial time.
6. Therefore w ∈ A ⇔ φ_{M,w} is satisfiable, so A ≤p SAT for every A ∈ NP.
**Exam tip:** Know the tableau idea and why the formula is polynomial – this proof is a standard long-answer question.

## Quick self-check
1. What makes a problem NP-complete? *It is in NP and every NP problem reduces to it in polynomial time.*
2. What does SAT ∈ NP use as a certificate? *A satisfying assignment.*
3. What does the Cook–Levin formula encode? *The accepting computation tableau of a nondeterministic polynomial-time TM.*
