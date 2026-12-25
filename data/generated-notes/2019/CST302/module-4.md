# Compiler Design (CST302) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module connects three backend topics: syntax-directed translation (attaching semantic actions to grammar productions), run-time environments (how programs are stored and executed in memory), and intermediate code generation (the representations a compiler produces before final code).

## Syntax-Directed Definitions
A syntax-directed definition (SDD) attaches attributes and semantic rules to grammar productions; attributes are evaluated at parse-tree nodes.
- **Synthesized attribute:** computed from the node's children (bottom-up).
- **Inherited attribute:** computed from the parent or siblings (context-dependent).
- A rule looks like `E → E1 + T { E.val = E1.val + T.val }`.
- The annotated parse tree shows attribute values at each node.

## S-Attributed and L-Attributed Definitions
- **S-attributed:** uses only synthesized attributes; evaluated bottom-up during LR parsing, with values kept on a stack beside the states.
- **L-attributed:** allows synthesized and inherited attributes, but inherited values depend only on the parent and left siblings; evaluated by a depth-first, left-to-right traversal.
- Every S-attributed definition is L-attributed, but not conversely.
**Exam tip:** Given a definition, classify it and state which parsing strategy can evaluate it.

## Bottom-Up Evaluation of S-Attributed Definitions
An LR parser evaluates an S-attributed definition naturally: when reducing `A → XYZ`, the values of X, Y and Z are already on the value stack, so the rule for A.val is computed and pushed.
- Keep a parallel value stack: shift pushes lexeme values; reduce pops |RHS| entries and pushes the computed value.
- This is the basis of yacc-style semantic actions such as `$$ = $1 + $3`.

## Run-Time Environments: Source Language Issues
Runtime organisation depends on source-language features.
- **Procedures:** each activation creates an activation record; recursion needs many records.
- **Scope:** static (lexical) versus dynamic scoping; a name is resolved by the declarations visible at that point.
- **Parameter passing:** by value, by reference, by name.
- **Control flow:** call/return nesting forms a tree of activations.

## Storage Organization
At run time, memory is divided into regions.
- **Code** area (fixed) and **static** area for global/static data.
- **Stack**, growing downward, holds activation records: parameters, locals, return address, temporaries.
- **Heap**, growing upward, serves dynamically allocated data.
- Heap and stack share free space; their collision is an overflow error.

## Storage-Allocation Strategies
- **Static allocation:** addresses fixed at compile time; no recursion or dynamic data.
- **Stack allocation:** activation records pushed on call and popped on return; supports recursion.
- **Heap allocation:** objects created and destroyed arbitrarily, managed by malloc/free or garbage collection.
- An activation record typically holds actual parameters, saved machine state, a control link, an access link for non-local names, and local data.

## Intermediate Languages and Graphical Representations
Intermediate representations bridge analysis and synthesis.
- **Graphical:** syntax trees, DAGs (shared subexpressions), control-flow graphs.
- **Textual:** three-address code, postfix notation, stack-machine code.
- A DAG shares repeated subexpressions, saving space and exposing common subexpression elimination.
**Exam tip:** Given an expression, draw its parse tree, its DAG, and its three-address code.

## Three-Address Code, Quadruples and Triples
Three-address code allows at most one operator per instruction, e.g. `t1 = b * c; t2 = a + t1`.
- **Quadruples:** records `(op, arg1, arg2, result)`; results name temporaries explicitly, easing reordering but requiring temporary management.
- **Triples:** records `(op, arg1, arg2)` where the result is the record's position; indirect triples add a pointer table so records can be reordered.
- For `a + b * c`: quadruples `(*, b, c, t1)` and `(+, a, t1, t2)`; triples `(0) * b c` and `(1) + a (0)`.
- Other forms include static single-assignment and stack code.

## Quick self-check
1. *Distinguish synthesized and inherited attributes.* - Synthesized attributes are computed from children; inherited attributes from the parent or siblings.
2. *Why can S-attributed definitions be evaluated bottom-up?* - Every value needed at a reduction is already on the parser's value stack.
3. *How do triples differ from quadruples?* - Triples have no result field; the result is the triple's position, while quadruples name results explicitly.
