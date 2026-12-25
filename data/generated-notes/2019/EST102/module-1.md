# PROGRAMMING IN C (EST102) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces the building blocks of C: character set, data types, operators and expressions, input/output, and the control statements that decide the flow of a program. These are the elements every later program - arrays, functions, pointers - is built from.

## Structure of a C program
A C program consists of preprocessor directives, functions and statements:
```c
#include <stdio.h>
int main(void) {
    printf("Hello\n");
    return 0;
}
```
Every program has exactly one `main` function where execution starts; `#include` brings library declarations, and statements end with a semicolon.

## Character set, constants, identifiers and keywords
- **Character set:** letters, digits, punctuation and special characters (`{}[]()#`, operators).
- **Constants:** integer (decimal, octal `0755`, hex `0x1F`), floating (`3.14`, `1e-3`), character (`'A'`), string (`"abc"`) and symbolic constants (`#define PI 3.14159`).
- **Identifiers:** names for variables/functions - start with a letter or underscore, no keywords, case-sensitive.
- **Keywords:** reserved words such as `int`, `if`, `for`, `return` (32 in standard C89).
- **Basic data types:** `char` (1 byte), `int` (usually 4), `float` (4), `double` (8), with `short`, `long`, `unsigned` modifiers.
- **Variables** are declared before use: `int count = 0;`.

## Operators and precedence
Arithmetic `+ - * / %`; relational `< > <= >= == !=`; logical `&& || !`; assignment `=`; increment/decrement `++ --`; conditional `?:`; bitwise `& | ^ ~ << >>`; `sizeof`.
Precedence (high to low, abbreviated): postfix `() [] ++ --` → unary `! ~ ++ -- sizeof` → `* / %` → `+ -` → shifts → relational → equality → bitwise AND/XOR/OR → `&&` → `||` → `?:` → assignment → comma.
**Bit-wise example:** `x & 0xF0` extracts the high nibble; `x << 1` multiplies by 2; `x ^ mask` toggles bits.
Integer division truncates: `7/2` is 3, and `%` gives the remainder 1.

## Expressions and statements; input/output
An expression produces a value; a statement is an expression terminated by `;`. Input/output uses `printf`/`scanf` with format specifiers (`%d`, `%f`, `%c`, `%s`, `%lf`):
```c
int n; float price;
scanf("%d %f", &n, &price);
printf("n=%d price=%.2f\n", n, price);
```
`&` is needed in `scanf` because it writes into the variable's memory location (except for strings).

## Control statements
**Selection:**
```c
if (x > 0) printf("positive");
else if (x < 0) printf("negative");
else printf("zero");

switch (choice) {
  case 1: printf("one"); break;
  default: printf("other");
}
```
**Iteration:**
```c
for (i = 0; i < n; i++) sum += a[i];
while (n > 0) { n--; }
do { n--; } while (n > 0);   // body runs at least once
```
**break** exits the nearest loop or switch; **continue** skips to the next iteration. Nested loops are common for tables and patterns; a `for` loop is preferred when the number of repetitions is known.

**Exam tip:** A frequent question asks you to trace a nested loop and predict its output, or to rewrite an `if-else` chain as a `switch`. Always check `break` statements, since a missing `break` causes fall-through.

## Quick self-check
1. **What is the difference between `x = 5` and `x == 5`?** The first assigns, the second compares; using `=` in an `if` condition is a classic bug.
2. **What does `17 % 5` evaluate to?** 2, the remainder of integer division.
3. **When does a `do-while` loop differ from a `while` loop?** The `do-while` body executes at least once because the condition is tested after the body.
