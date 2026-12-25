# Logic for Computer Science (CS367) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers binary decision diagrams (BDDs): how Boolean functions are represented as ordered decision graphs, how they are reduced to a canonical form, how operations and quantified formulas are computed on them, and why variable ordering matters.

## Boolean functions and decision diagrams
A Boolean function maps {0,1}ⁿ to {0,1}. A decision diagram represents it by repeatedly testing one variable: at a node labelled x, the low edge is taken when x = 0 and the high edge when x = 1, until a terminal 0 or 1 is reached.

- A **BDD** is such a directed acyclic graph, possibly with redundant nodes and repeated subgraphs.
- An **OBDD (ordered BDD)** respects a fixed total order of variables: along every path the variables appear in that order.
- A **reduced OBDD (ROBDD)** additionally removes duplicate nodes and nodes whose two children are identical.

**Past KTU question:** "What are ordered binary decision diagrams?" An OBDD is a canonical decision graph for a Boolean function in which every path tests the variables according to one global order, so the diagram can be shared and compared efficiently.

## Reduction and canonicity
Reduction rules:
1. Merge isomorphic subgraphs (same variable, same low and high children).
2. Eliminate a node whose low and high children are equal (replace it by that child).

For a fixed variable ordering, the ROBDD is **canonical**: every Boolean function has exactly one. This gives a powerful equivalence test - two formulas are equivalent iff their ROBDDs have the same root node.

**Past KTU question:** "How can you determine if two formulas are identical using BDD?" Build the ROBDD of each with the same variable order and compare the root pointers (or compute the XOR with apply and check whether it reduces to the 0 terminal).

**Exam tip:** canonicity is the whole point of reduction - without it, comparison would require searching the graphs.

## The apply algorithm
All binary operations are computed by Shannon expansion, f = (¬x ∧ f|x=0) ∨ (x ∧ f|x=1), with memoisation:

```
apply(op, u1, u2):
  if u1 and u2 are terminals: return op(u1, u2)
  if (op, u1, u2) is in the cache: return cached result
  x = first variable among u1, u2 in the ordering
  r0 = apply(op, u1|x=0, u2|x=0)
  r1 = apply(op, u1|x=1, u2|x=1)
  r = mk(x, r0, r1)      # mk merges duplicates and removes r0 == r1
  cache (op, u1, u2) -> r
  return r
```

**Past KTU question:** "Write an algorithm to apply operators on ordered BDDs." - the pseudocode above; the cache makes the complexity about O(|u1|·|u2|) instead of exponential.

## Constructing a reduced BDD
**Past KTU question:** "Construct a reduced BDD for (p ∧ q) ∨ (p ∧ r)." With the order p < q < r:

1. Simplify: f = p ∧ (q ∨ r).
2. Shannon on p: f|p=0 = 0, f|p=1 = q ∨ r.
3. Node q for q ∨ r: high = 1, low = node r.
4. Node r: high = 1, low = 0.

Result: root p (low → 0, high → q), q (high → 1, low → r), r (high → 1, low → 0). No node has equal children and no two nodes are isomorphic, so it is already reduced (3 internal nodes plus the terminals).

**Past KTU question:** "Show the tree representation of the formula ∀x(¬∃y p(x,y) ∨ ¬∃y p(y,x))." As a parse tree:

```
            ∀x
             |
             ∨
           /   \
          ¬     ¬
          |     |
         ∃y    ∃y
         |     |
        p(x,y) p(y,x)
```

For BDD purposes the quantifier-free propositional structure is what is represented; quantified formulas are handled with the quantifier operations below.

## Quantifiers in BDDs
**Past KTU question:** "Explain how universal and existential quantifiers are represented in BDDs."

- Existential: ∃x f = f|x=0 ∨ f|x=1 - compute the two cofactors and OR them with apply.
- Universal: ∀x f = f|x=0 ∧ f|x=1 - compute the two cofactors and AND them (equivalently ∀x f = ¬∃x ¬f).
- Nested quantifiers are eliminated one variable at a time; after elimination the variable no longer appears in the diagram.

**Exam tip:** quantifier elimination on BDDs is exactly Shannon expansion followed by a Boolean operation - no separate data structure is needed.

## Variable ordering and complexity
The size of a BDD depends dramatically on the variable order:

- Some functions are compact under one order and exponential under another (e.g. the multiplier or certain adder functions).
- Choosing a good order is itself hard; heuristics (fan-in, interleaving, dynamic reordering by sifting) are used in practice.
- Operations: apply is polynomial in the sizes of its operands; negation is a simple swap of terminals (or a complement flag); variable restriction is a traversal.

Applications include hardware verification, equivalence checking, model checking (symbolic), and SAT-solving support.

## Quick self-check
1. **What makes an OBDD reduced?** Answer: no duplicate nodes and no node whose low and high children are equal.
2. **Why is the ROBDD canonical?** Answer: for a fixed variable order, each Boolean function has exactly one reduced representation.
3. **How is ∃x f computed on a BDD?** Answer: f|x=0 ∨ f|x=1, using restriction and apply.
