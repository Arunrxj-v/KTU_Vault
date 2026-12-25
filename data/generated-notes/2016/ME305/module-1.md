# Computer Programming & Numerical Methods (ME305) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces computer programming concepts and the basics of C++: program structure, data types, operators, statements and input/output streams, with algorithms and flowcharts as the design tools.

## Programming fundamentals
**Definition:** a program is a sequence of instructions that a computer executes to solve a problem.

- **Internal representation of data:** integers in binary (two's complement for negatives), floating-point numbers in IEEE 754 format (sign, exponent, mantissa), characters in ASCII/Unicode.
- **Algorithm:** a finite, ordered set of unambiguous steps solving a problem.
- **Flowchart symbols:** oval (start/stop), parallelogram (input/output), rectangle (process), diamond (decision), arrows (flow).
- **Procedure-oriented programming (POP):** emphasises functions and the sequence of actions; data is shared.
- **Object-oriented programming (OOP):** organises code around objects combining data and behaviour, with encapsulation, inheritance and polymorphism.

**Exam tip:** contrast POP and OOP with a small example - a "student" record is a struct in POP but a class with methods in OOP.

## Structure of a C++ program
```cpp
#include <iostream>
using namespace std;
int main() {
    cout << "Hello" << endl;
    return 0;
}
```
- Preprocessor directives (`#include`), function `main`, statements ending with semicolons, braces delimiting blocks, comments (`//`, `/* */`).

## Keywords, identifiers and data types
- **Keywords** are reserved words (`int`, `float`, `if`, `class`, ...) and cannot be reused as names.
- **Identifiers** name variables, functions and classes - start with a letter or underscore, no spaces, case-sensitive.
- **Data types:** `int`, `float`, `double`, `char`, `bool`, `string`, and enumeration (`enum`).
- **Constants and variables:** a variable is a named memory location whose value can change; a constant (`const`) cannot. Declaration gives a type and name; initialisation assigns a first value.

## Operators
- Assignment `=`, arithmetic `+ - * / %`
- Relational `< <= > >= == !=`
- Logical `&& || !`
- Increment/decrement `++ --` (prefix and postfix differ)
- Conditional (ternary) `?:`

**Exam tip:** integer division truncates - `7/2` is 3, while `7.0/2` is 3.5; the modulus operator `%` works only with integers.

## Statements and input/output
- **Simple statements** end with `;`; **compound statements** are blocks in braces.
- **Declaration statements** define variables and their types.
- **Input/output streams:** `cin >> variable;` reads from the keyboard; `cout << expression;` writes to the screen; `endl` inserts a newline and flushes. Header `<iostream>` provides them.

## Quick self-check
1. *Differentiate POP and OOP.* POP organises around procedures and shared data; OOP organises around objects that combine data and methods.
2. *What is the difference between `x++` and `++x`?* Postfix returns the old value then increments; prefix increments then returns the new value.
3. *Why does `7/2` give 3?* Both operands are integers, so integer division truncates the fraction.
