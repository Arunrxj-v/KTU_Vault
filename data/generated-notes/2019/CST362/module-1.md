# Programming In Python (CST362) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the Python programming environment and the elementary building blocks of programs: expressions, strings, numeric types, and control statements. It emphasizes reading and fixing syntax errors early, then using selection and iteration to express algorithms.

## The Python Environment: Shell, IDLE and Notebooks
- The **interactive shell** (REPL) reads an expression, evaluates it, and prints the result immediately - ideal for experiments and quick checks.
- **IDLE** is Python's bundled editor with syntax highlighting, an interactive window, and a debugger; scripts are saved as `.py` files and run from the editor or terminal.
- **Jupyter/IPython notebooks** mix code cells, formatted text, and output (including plots), which makes them popular for data work and classroom demonstrations.
- Running `python script.py` executes a file top to bottom; `python -i` drops into the shell afterwards for inspection.

## Syntax Errors and How Python Works
- Python first **tokenizes** and **parses** the source; a malformed line raises a `SyntaxError` before any statement runs.
- Common errors: missing colon after `if`/`for`, unbalanced brackets, inconsistent indentation, and misspelled keywords.
- Indentation defines blocks - four spaces is the standard and mixing tabs with spaces is an error.
- Runtime errors (`NameError`, `TypeError`, `ZeroDivisionError`) occur only while executing; logic errors produce wrong output with no message and need testing.

**Exam tip:** Distinguish syntax, runtime and logical errors with one example each - this is a frequent 3-mark question.

## Software Development Process
- Typical cycle: analyze the problem, design the algorithm, code it, test with sample and edge cases, then debug and document.
- Incremental development - writing and testing a small piece at a time - catches errors while the code is still small.
- A **case study** approach (for example, a simple calculator or grade classifier) shows how requirements become functions and control flow.

## Basic Coding Skills
- **Strings:** sequences of characters in quotes (`'abc'`, `"abc"`); concatenation with `+`, repetition with `*`, indexing `s[0]`, slicing `s[1:3]`.
- **Assignment and comments:** `x = 10` binds a name to an object; `#` starts a comment that Python ignores.
- **Numeric types:** `int`, `float`, `complex`; `bool` is a subclass of `int`. Integer division `//`, remainder `%`, power `**`.
- **Character set:** Python 3 source is Unicode (UTF-8 by default), so strings can contain any Unicode character.
- **Expressions** combine literals, names, operators and calls; operator precedence follows PEMDAS with comparisons and boolean operators below arithmetic.
- **Built-in functions and modules:** `len`, `abs`, `round`, `input`, `print`; `import math` gives `math.sqrt`, `math.pi`, and so on.

## Control Statements - Iteration
- `for i in range(n):` iterates over a sequence; `while condition:` repeats while the condition stays true.
- `range(start, stop, step)` generates numbers lazily (stop excluded).
- `break` exits the loop, `continue` skips to the next iteration, and an optional `else` runs only when the loop finishes without `break`.
- **Formatting output:** f-strings `f"{value:.2f}"` and `str.format` control width, decimals and alignment.

## Selection Structures
- `if`, `if-else`, and `if-elif-else` choose exactly one branch; conditions may combine comparisons with `and`, `or`, `not`.
- Python has no `switch` statement in the classic sense; `elif` chains, dictionaries of functions, or `match`/`case` (Python 3.10+) express multiway selection.
- Truthiness: `0`, `''`, `[]`, `{}`, `None` and `False` are false; most other objects are true.

## Conditional Iteration, Testing and Lazy Evaluation
- A sentinel-controlled `while` loop repeats until a special value (e.g., `-1` or `"quit"`) is read; a count-controlled loop repeats a known number of times.
- Test loops with normal, boundary, and invalid input; print intermediate values or use assertions while debugging.
- **Lazy evaluation:** `and`/`or` short-circuit (the second operand is evaluated only if needed), and `range` produces values on demand instead of storing the whole sequence - important for efficiency.

## Quick self-check
1. What is the difference between a syntax error and a runtime error? - A syntax error is detected before execution; a runtime error occurs while the program runs.
2. Which loop is appropriate when the number of repetitions is unknown? - A `while` loop, often sentinel-controlled.
3. Why is `range(10)` memory-efficient? - It generates values lazily instead of building a list.
