# Compiler Design (CST302) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves to bottom-up parsing: recognising a production's right-hand side on the stack and reducing it to the left-hand side. It covers handles, shift-reduce and operator-precedence parsing, and the LR family (SLR, canonical LR, LALR) with table construction.

## Handle Pruning
A **handle** is a substring of a right-sentential form that matches the right-hand side of a production, and whose reduction to the left-hand side is one step of a reverse rightmost derivation. **Handle pruning** repeatedly locates and reduces handles until the start symbol is reached - the essence of bottom-up parsing.
- A handle is a RHS together with its position in the sentential form, not merely a matching string.
**Exam tip:** Write the rightmost derivation of `id + id * id`, then reverse it to show the handle sequence.

## Shift-Reduce Parsing
A shift-reduce parser uses a stack and an input buffer with four possible actions.
- **Shift:** push the next input symbol.
- **Reduce:** replace a handle on top of the stack by the LHS of its production.
- **Accept:** the start symbol is alone on the stack and input is exhausted.
- **Error:** no valid action.
Conflicts (shift/reduce or reduce/reduce) arise for ambiguous or non-LR grammars, resolved by the table, precedence, or a stronger grammar.

## Operator Precedence Parsing (Concept)
A simple shift-reduce technique for expression grammars with no ε-productions and no adjacent non-terminals.
- Precedence relations `<`, `>` and `=` are defined between terminals, based on their roles in handles.
- The parser compares the top terminal on the stack with the lookahead to choose shift or reduce.
- A handle is delimited by `<` ... `>`; `=` appears between consecutive terminals inside a handle.

## LR Parsing
LR parsers scan left to right, build a rightmost derivation in reverse, and may use lookahead - the most powerful practical shift-reduce family.
- Structure: a stack of states and grammar symbols, an input stream, and a table with `action` and `goto` entries.
- `action[state, a]` is shift, reduce, accept or error; `goto[state, A]` gives the next state.
- **Items** (productions with a dot) represent the parser's position; closure and goto build item sets.
**Exam tip:** The LR parsing algorithm is identical for SLR, LR(1) and LALR - only the table construction differs.

## Constructing SLR Parsing Tables
SLR (Simple LR) uses LR(0) item sets plus FOLLOW sets to fill reduce entries.
1. Augment the grammar: `S′ → S`.
2. Build the canonical collection of LR(0) items with closure and goto.
3. Add shift entries from the state transitions.
4. For a completed item `A → α.` in state i, add reduce on every terminal in FOLLOW(A); `S′ → S.` gives accept.
5. Two entries in one cell mean a conflict - the grammar is not SLR.
SLR is compact but can fail when FOLLOW is too coarse.

## Constructing Canonical LR(1) Tables
Canonical LR(1) items carry a lookahead: `[A → α.β, a]`, so reductions are entered only for lookaheads possible in context.
- Closure adds `[B → .γ, b]` for each production `B → γ`, where b ∈ FIRST(βa).
- Reduce entries use the item's lookahead.
- More powerful than SLR (fewer conflicts), but the number of states is much larger.

## Constructing LALR Parsing Tables
LALR (Look-Ahead LR) merges LR(1) states that have the same core (LR(0) items) but different lookaheads.
- Merge corresponding items, unioning their lookaheads.
- It has the same number of states as SLR while keeping most of LR(1)'s power.
- Merging can introduce reduce/reduce conflicts absent from LR(1), but never shift/reduce ones.
**Exam tip:** For a small grammar, build the LR(0) items and SLR table, then compare with LR(1)/LALR; show a grammar that is LR(1) but not SLR.

## Quick self-check
1. *What is a handle?* - A substring matching a production's RHS that can be reduced during a reverse rightmost derivation.
2. *How does LALR differ from SLR?* - SLR reduces on FOLLOW sets over LR(0) items; LALR merges LR(1) items by core, giving finer lookaheads with SLR's state count.
3. *When does a shift/reduce conflict occur?* - When a state has a shift action and a completed item requesting a reduce on the same lookahead.
