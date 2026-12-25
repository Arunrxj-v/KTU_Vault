# Theory of Computation (PCCST302) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module connects finite automata with regular expressions and regular grammars, then studies the closure and decision properties of regular languages and proves limits with the pumping lemma. It closes with context-free grammars: formal definitions, design, derivations, parse trees, ambiguity and the role of CFGs in programming languages.

## Regular expressions
- For alphabet Σ, the regular expressions over Σ are built from ∅, ε and a ∈ Σ by union (r1 + r2), concatenation (r1r2) and Kleene star (r*). Parentheses group subexpressions.
- Each expression denotes a language: L(∅) = ∅, L(ε) = {ε}, L(a) = {a}, L(r1 + r2) = L(r1) ∪ L(r2), L(r1r2) = L(r1)L(r2), L(r*) = L(r)*.
- Building an expression means describing a pattern compositionally, e.g. strings over {a, b} with an even number of a's: (b*ab*ab*)* + b*.
- Regular expressions and finite automata are equivalent: every FA has an equivalent expression and vice versa.
- **FA to RE:** eliminate states one by one, labelling edges with generalized expressions (state elimination), or use the dynamic-programming construction of Linz/Hopcroft.
- **RE to FA:** Thompson's construction builds an ε-NFA recursively with two new states per operator; the ε-NFA is then converted to a DFA if needed.

## Regular grammars and pattern matching
- A **regular grammar** is a linear grammar with productions A → aB or A → a (right-linear), or A → Ba or A → a (left-linear).
- Regular grammars generate exactly the regular languages; convert grammar to NFA (nonterminals become states) and NFA to right-linear grammar (states become nonterminals).
- Text editors and grep compile regular expressions to automata.

**Exam tip:** Conversion questions are usually marked for each construction step; state which direction you are doing and keep a diagram of the intermediate automaton.

## Properties of regular languages
- **Closure:** regular languages are closed under union, intersection, complement, concatenation, star, reversal, difference and homomorphism; proofs combine automata or regular expressions and, for complement, determinize and swap final/non-final states.
- **Decision properties:** given finite representations one can decide emptiness, finiteness, membership and equality (using product constructions and minimization).
- **Pumping lemma:** for every regular language L there exists p such that every w ∈ L with |w| ≥ p can be written w = xyz with |xy| ≤ p, |y| ≥ 1 and xy^i z ∈ L for all i ≥ 0. Proof: a DFA for L with p states repeats a state on the first p symbols.

## Proving non-regularity
- Assume L is regular, take the pumping length p, choose a clever string w ∈ L, and for every allowed split show a pumped string outside L - a contradiction.
- Classic examples: {a^n b^n | n ≥ 0}, palindromes over {a, b}, {a^p | p prime}.
- The lemma is necessary but not sufficient: some non-regular languages satisfy it, so it can only prove non-regularity, never regularity.

## Context-free grammars
A CFG is G = (V, T, S, P): variables (nonterminals) V, terminals T, start symbol S and productions A → α with α ∈ (V ∪ T)*.
- **Designing grammars:** define a recursive structure (balanced symbols, arithmetic expressions, statements) and write productions per case.
- **Derivations:** leftmost and rightmost derivations expand the first/last nonterminal at each step; a sentential form is any intermediate string.
- **Parse trees:** root S, leaves read off a derived string; each internal node is a production A → α.
- **Ambiguity:** a grammar is ambiguous if some string has two distinct parse trees (or two leftmost derivations). Precedence and associativity can resolve ambiguity by restructuring productions.
- **Inherent ambiguity:** some context-free languages have no unambiguous grammar.
- CFGs describe the syntax of programming languages (expressions, nested blocks) and are used in parsing (top-down/bottom-up).

## Quick self-check
1. What language does (a + b)*aba(a + b)* denote? All strings over {a, b} containing aba.
2. Why can the pumping lemma not prove a language regular? It is a necessary condition only; non-regular languages can satisfy it.
3. What makes a grammar ambiguous? Some string has two different parse trees.
