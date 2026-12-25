# Programming Methodologies (CST282) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Control structures decide the order in which statements execute, and functions break programs into reusable pieces. This module covers selection, iteration and the design of functions, including recursion.

## Selection Statements

**Definition:** Constructs that choose among alternative paths based on a condition.

- `if` executes a block when a condition is true; `if-else` chooses between two blocks; the `else-if` ladder handles many cases.
- `switch` selects among constant labels and usually needs `break` to prevent fall-through.
- Conditions are boolean expressions built from relational and logical operators; nesting is possible but should stay readable.

**Exam tip:** Draw the truth table for compound conditions and always handle the case where no condition matches.

## Iteration (Loops)

**Definition:** Repetition of a block while a condition holds or for a fixed number of times.

- `while` tests before the body; `do-while` tests after, so the body runs at least once; `for` combines initialization, condition and update.
- `break` exits the loop, `continue` skips to the next iteration.
- Standard patterns: summing, counting, finding the maximum, factorial, checking primality, and printing number patterns.
- Nested loops multiply the work: an outer loop of n iterations containing an inner loop of n does O(n²) steps.

**Exam tip:** Trace small examples by hand and check the loop condition for the off-by-one error; state the loop invariant.

## Functions

**Definition:** A named, parameterized block that performs a task and optionally returns a value.

- Components: name, parameter list, return type and body; a function is called with arguments.
- Call by value copies the argument; call by reference passes the address so the function can modify the caller's variable.
- Local variables live only during the call; global variables are visible throughout, which is powerful but risky.
- Recursion solves a problem by calling itself on a smaller input; it needs a base case and a step that moves toward it, and uses the call stack.

**Exam tip:** For recursion, always give base case + recursive case and a trace (for example factorial(4) = 4 × factorial(3) ...).

## Quick self-check

1. What is the difference between while and do-while? (do-while executes the body at least once.)
2. What is call by reference? (Passing an address so the function can modify the caller's variable.)
3. What two parts must every recursive function have? (A base case and a recursive case that progresses toward it.)
