# Computer Programming (CS100) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the building blocks of C programming: how source code is preprocessed before compilation, the primitive data types and their qualifiers, the operator set used to build expressions, and the input/output and control-flow statements that give a program its logic. These basics underpin every later topic - arrays, pointers, functions and files - because all of them are expressed in this syntax.

## Preprocessor directives and header files
The C preprocessor runs before the compiler and performs textual substitution on the source file.

- Directives begin with `#`: `#include`, `#define`, `#undef`, `#ifdef`, `#ifndef`, `#if`, `#else`, `#endif`.
- `#include <stdio.h>` searches the system include path; `#include "myheader.h"` searches the current directory first.
- `#define PI 3.14159` defines a macro constant. Macros are substituted textually, so `#define SQ(x) ((x)*(x))` needs the parentheses to avoid precedence bugs.
- Header files hold declarations of library functions, macros and types - `stdio.h` for I/O, `math.h` for maths, `string.h` for string handling.

**Exam tip:** Explain that `#include` is not a statement but a preprocessor directive processed before compilation; conditional compilation directives help write portable code.

## Data types and qualifiers
C offers basic, derived and user-defined types.

- Basic types: `char` (1 byte), `int`, `float`, `double`, and `void` (no value).
- Qualifiers `short`, `long`, `signed`, `unsigned` modify basic types - they change range and size, not the kind of value.
- Sizes are implementation-dependent; check with `sizeof`, e.g. `printf("%zu", sizeof(int));`.
- Constants: integer (`10`, `0xA`, `010` - decimal, hex, octal), real (`3.14`, `2.5e-3`), character (`'A'`) and string (`"hello"`) literals.

**Exam tip:** Remember `char` is a small integer type storing a character code, and unsigned types wrap around modulo 2^n instead of going negative.

## Operators and expressions
An expression combines operands with operators; its value follows precedence and associativity rules.

- Arithmetic `+ - * / %`: integer division truncates, and `%` works only on integers.
- Relational/logical `== != < > <= >=` and `&& || !`: relations yield 0 (false) or 1 (true).
- Bitwise `& | ^ ~ << >>`, assignment `= += -= *= /=`, increment/decrement `++ --`, conditional `?:`, and casts `(int)`.
- Example: `2 + 3 * 4` evaluates to 14 because `*` binds tighter than `+`; parentheses make intent explicit.

**Exam tip:** Be ready to distinguish `=` (assignment) from `==` (comparison) - a classic source of exam questions and real bugs.

## Data input and output
Standard I/O functions are declared in `stdio.h`.

- `printf("format", args...)` uses format specifiers `%d %f %c %s %x %o %ld` and escape sequences `\n \t`.
- `scanf("format", &var...)` needs addresses - the `&` is omitted for arrays and strings.
- Character I/O uses `getchar()`/`putchar()`; line I/O uses `fgets()`/`puts()`.
- Example: `int n; scanf("%d", &n); printf("%d\n", n);`

**Exam tip:** Forgetting `&` in `scanf`, or using a wrong format specifier, are the two most common mistakes - and common viva questions.

## Control statements
Control statements alter sequential execution.

- Selection: `if`, `if-else`, `else-if` ladder, and `switch-case` with `break` and an optional `default`.
- Iteration: `while`, `do-while` (always executes at least once) and `for`.
- Jump: `break` leaves the nearest loop/switch, `continue` jumps to the next iteration, `goto` jumps to a label (best avoided), `return` exits a function.
- Nested loops are frequently tested through pattern-printing and series-sum problems.

**Exam tip:** Know that `switch` labels must be integer constant expressions and that omitting `break` causes fall-through into the next case.

## Quick self-check
1. Difference between `#include <stdio.h>` and `#include "stdio.h"`? - Angle brackets search the system include path; quotes search the current directory first.
2. What does `printf("%d", 7 / 2);` print? - `3`, because both operands are integers and division truncates.
3. When does a `do-while` loop differ from a `while` loop? - The `do-while` body runs at least once, since the condition is tested after the body.
