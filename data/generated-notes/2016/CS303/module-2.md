# System Software (CS303) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies the macro processor - the system software that expands macros in assembly and other languages. It covers macro definition and expansion, a one-pass macro processor algorithm, nested macro calls, and recursive macro expansion. The key data structure is the definition table (MDT), the macro name table (MNT) and the argument list array (ALA).

## Macro Definition & Expansion
A macro is a named block of source lines that is substituted wherever the name appears.

- Definition: `MACRO` ... `MEND` block with a name and optional parameters:
  ```
  MACRO
  INCR &X
  LDA &X
  ADD ONE
  STA &X
  MEND
  ```
- The macro processor stores the body in the Macro Definition Table (MDT), and the name with parameter info in the Macro Name Table (MNT).
- Expansion: on seeing `INCR A`, the processor copies the body from the MDT, substituting actual arguments for formal parameters (via the Argument List Array).
- Macros differ from subroutines: macros are expanded at assembly time (code duplicated), subroutines are called at run time (single copy).
- Helps shorten source code and avoid repetitive coding.

**Exam tip:** Compare macro vs subroutine explicitly: source-level expansion vs run-time transfer of control, code size trade-offs.

## One-Pass Macro Processor Algorithm
A one-pass macro processor expands macros as it scans the source once.

- Data structures: MNT (name, #params, MDT index), MDT (body lines with `&param` markers), ALA (actual arguments per expansion).
- Algorithm outline:
  1. Scan a line.
  2. If `MACRO`, read the definition into the MDT, record it in the MNT.
  3. If the line is a macro name, push the expansion level, fill the ALA with actual arguments, and start copying MDT lines.
  4. While expanding, substitute `&param` with ALA values.
  5. `MEND` pops the level; scanning resumes at the saved source position.
- Handles nesting with a stack of (MDT pointer, ALA pointer, return location).

**Exam tip:** Be ready to trace the algorithm's tables on a small example - showing MNT, MDT and ALA entries is usually worth most of the marks.

## Nested Macro Calls
A macro body may itself invoke another macro.

- Example: `MACRO INNER ... MEND` used inside `MACRO OUTER ... INNER ... MEND`.
- When expanding OUTER, the processor encounters INNER and must expand it before continuing OUTER's body.
- Requires a stack of expansion contexts: each level needs its own ALA and MDT pointer.
- Depth limit prevents infinite nesting; parameters of the outer macro may be used as arguments of the inner call.

**Exam tip:** Emphasize the stack discipline - the saved return position and parameter arrays at each nesting level.

## Recursive Macro Expansion
A macro that calls itself is recursive.

- Example: a macro `POWER &N` that expands `POWER &N-1` for `N > 0` and stops at `N = 0`.
- Danger: unbounded recursion if the base condition is not eventually satisfied - expansion could be infinite.
- The processor must check for expansion depth limits and for parameter changes that guarantee termination.
- Implementation uses the same expansion stack, with each recursive call having its own argument values.
- Careful design needed: conditionals (e.g. `AIF`) inside macro bodies control whether recursion continues.

**Exam tip:** Explain how conditional assembly directives act as the base case for recursion; compare with recursive function calls.

## Quick self-check
1. What do MNT, MDT and ALA stand for? - Macro Name Table, Macro Definition Table, Argument List Array.
2. How does a macro differ from a subroutine? - The macro is expanded in place at assembly time; a subroutine is a single copy called at run time.
3. Why is a stack needed for nested macros? - To save each expansion's parameters and return position while an inner macro expands.
