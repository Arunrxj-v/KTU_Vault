# Programming in C (GXEST204) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the building blocks of C - character set, tokens, data types, operators, input/output and program structure - and then control statements. Small programs combining these are the expected outcome.

## C fundamentals: tokens and data types
The **character set** includes letters, digits, special symbols and whitespace. A C program is made of **tokens**: keywords, identifiers, constants, operators and separators.
- **Keywords** (int, if, while, return...) are reserved, lowercase words.
- **Identifiers** name variables and functions: letters, digits and underscore, not starting with a digit.
- **Constants**: integer (10, 0x1A), floating (2.5, 1e3), character ('A'), string ("hello") and symbolic constants via `#define`.
- **Basic data types:** `int`, `float`, `double`, `char`, with modifiers `short`, `long`, `unsigned`.
- **Variables** are declared before use: `int count = 0;`
- **Format specifiers:** `%d`, `%f`, `%c`, `%s`, `%x`.

## Operators, precedence and expressions
- Arithmetic: `+ - * / %`; integer division truncates.
- Relational: `< <= > >= == !=`; logical: `&& || !`.
- Assignment: `=` and compound forms `+=`, `-=`.
- Increment/decrement: `++`, `--` (prefix/postfix).
- **Bitwise operators:** `&` (AND), `|` (OR), `^` (XOR), `~` (NOT), `<<` (left shift), `>>` (right shift). Example: 5 & 3 = 0101 & 0011 = 0001 = 1.
- **Precedence:** unary > arithmetic > shift > relational > equality > bitwise AND/OR > logical > assignment. Use parentheses when in doubt.

## Input/output statements and program structure
Standard structure:
```c
#include <stdio.h>
int main(void) {
    int a, b, sum;
    printf("Enter two numbers: ");
    scanf("%d %d", &a, &b);
    sum = a + b;
    printf("Sum = %d\n", sum);
    return 0;
}
```
- `printf` formats output; `scanf` reads formatted input into addresses (note the `&`).
- Every statement ends with a semicolon; `main` returns an integer status.

## Control statements: selection
- `if (condition) statement;`
- `if ... else ...` chooses between two paths.
- **Nested if** handles multiple ranges; **else-if ladder** chains conditions.
- `switch (expr) { case 1: ...; break; default: ...; }` selects among constants; without `break`, control falls through.

## Control statements: iteration
- `while (cond) { ... }` tests before each pass.
- `do { ... } while (cond);` runs at least once.
- `for (init; cond; update) { ... }` is the compact counted loop.
- `break` exits the loop immediately; `continue` skips to the next iteration.
- **Nested loops** place one loop inside another - used for tables, patterns and matrix work.
**Exam tip:** For any loop question, trace the variables in a table; most errors are off-by-one updates.

## Quick self-check
1. Value of 5 & 3? — 1.
2. Which loop always executes at least once? — do-while.
3. What does `break` do inside a switch? — It stops execution from falling into the next case.
