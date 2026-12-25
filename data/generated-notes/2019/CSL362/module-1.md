# Programming In Python (CSL362) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module starts with the Python environment itself - the interactive shell, IDLE and IPython notebooks - before moving to the basic building blocks of programs: strings, numbers, expressions, comments and built-in functions. It closes with control statements: selection with if/elif/else, iteration with for and while, formatted output, and the idea of lazy evaluation.

## Getting Started with Python
Python is an interpreted, high-level language whose programs are run by the Python Virtual Machine (PVM).
- **Interactive shell (REPL):** reads a statement, evaluates it and prints the result immediately; state persists between lines.
- **IDLE:** the bundled development environment with editor, interactive shell and basic debugger.
- **IPython notebooks:** mix code cells, output and prose in one document; the kernel keeps variable state alive between cells, which makes them popular for experiments and data work.
- **How Python works:** source code is first compiled to bytecode (`.pyc`), then executed by the PVM. This is why Python is called interpreted even though a compilation step exists.

**Detecting and correcting syntax errors:** the parser reports `SyntaxError` with a caret at the offending position - a missing colon after `if`, unbalanced brackets or bad indentation. Errors that only appear during execution (`NameError`, `TypeError`, `ZeroDivisionError`) are runtime errors, not syntax errors.

**Exam tip:** Be able to distinguish syntax errors (detected while parsing, before anything runs) from runtime errors (raised while executing a statement).

## The Software Development Process
Program development is iterative, not a single step:
1. **Analyse** the problem and state requirements.
2. **Design** the solution - data and algorithms, often as functions.
3. **Implement** the design in code.
4. **Test and debug** against expected outputs.
5. **Maintain** and extend the program.

A case study (for example a payroll or grade calculator) shows how requirements become functions, and how each function is tested before the next is written. Growing a program in small verified increments keeps defects local.

## Basic Coding Skills
- **Strings:** sequences of characters in quotes (`'hello'`, `"hello"`); indexing `s[0]`, concatenation `+`, repetition `*`.
- **Assignment:** `name = value` binds a name to an object; the same name can later refer to another object.
- **Comments:** text after `#` is ignored by the interpreter and documents intent.
- **Numeric data types:** `int` (arbitrary precision), `float` (IEEE-754 double), `complex`; `bool` is a subtype of `int`.
- **Character sets:** Python 3 source is Unicode; strings are sequences of Unicode code points.
- **Expressions:** combinations of literals, names and operators `+ - * / // % **` plus comparisons and `and/or/not`, evaluated with precedence rules (parentheses override).
- **Built-in functions and modules:** `print()`, `input()`, `len()`, `int()`, `float()`, `str()`, `abs()`, `round()`, `type()`; `import math` then `math.sqrt(16)`.

Tiny example:
```python
radius = float(input('radius? '))
area = math.pi * radius ** 2
print(f'area = {area:.2f}')
```

## Control Statements
**Selection structure:** `if` / `elif` / `else` executes exactly one branch. Classic Python has no `switch-case`; a chain of `elif` or a dictionary dispatch is used instead (`match-case` exists from Python 3.10).

**Iteration:** `while` repeats while a condition holds; `for` iterates over any iterable (`range`, string, list). `range(start, stop, step)` is the usual numeric driver. `break` exits the loop and `continue` skips to the next iteration.

**Formatting text for output:** f-strings (`f'{value:.2f}'`), `format()`, and `%` formatting control field width, alignment and decimals.

**Conditional iteration case study:** read values until a sentinel (`-1` or an empty line), accumulate a total inside `while`, and print a summary afterwards.

**Testing control statements:** exercise every branch, test loop boundaries (zero, one, many iterations) and confirm termination.

**Lazy evaluation:** values are computed only when actually needed. `range` and generators produce items on demand, and `and`/`or` short-circuit - the second operand is not evaluated when the first already decides the result.

## Quick self-check
1. **Syntax error vs runtime error?** - Syntax errors are caught while parsing the source; runtime errors appear only when a statement executes.
2. **What does `range(2, 10, 3)` produce?** - 2, 5, 8.
3. **Why is `and` called short-circuit?** - The second operand is evaluated only if the first does not already determine the result.
