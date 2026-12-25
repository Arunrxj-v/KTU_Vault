# Programming in C (GXEST204) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers modular programming in C - functions, recursion, macros and command-line arguments - together with the structured data types structure and union, and storage classes.

## Functions
A **function** is a named block that performs a task and can return a value.
- **Definition:** return type, name, parameter list and body.
- **Prototype:** declaration before use, e.g. `int add(int, int);`.
- **Call:** `sum = add(a, b);`
- **Parameter passing:** by value (a copy is sent) - arrays, however, decay to pointers, so their contents can be changed.
```c
int add(int x, int y) { return x + y; }
```

## Recursion
**Recursion** is a function calling itself with a smaller input, combined with a base case.
- Factorial: `n! = n * (n-1)!`, with `0! = 1`.
- Fibonacci: `fib(n) = fib(n-1) + fib(n-2)` with `fib(0)=0, fib(1)=1`.
- Every recursion needs a terminating base case; otherwise the stack overflows.
- Recursion is elegant but usually uses more memory than iteration.

## Passing arrays to functions
An array name passed to a function becomes a pointer to its first element: `void show(int a[], int n)`. Changes to `a[i]` inside the function affect the original array; the size must be passed separately.

## Macros and command-line arguments
- `#define SQUARE(x) ((x)*(x))` is expanded by the preprocessor - no type checking, and parentheses are essential.
- `main` can accept arguments: `int main(int argc, char *argv[])`; `argc` counts the program name plus arguments, and `argv` holds them as strings (convert numbers with `atoi`).

## Structures
A **structure** groups variables of different types under one name.
```c
struct student { char name[20]; int roll; float mark; };
struct student s1 = {"Arun", 12, 88.5};
s1.mark = 90;
```
- Access members with the dot operator; through a pointer, use `->`.
- **Array of structures:** `struct student list[50];` - one record per element.
- **Passing a structure to a function:** by value (copy) or by pointer (efficient, modifiable).

## Union
A **union** is like a structure but all members share the same memory - only one member holds a valid value at a time. Its size equals that of its largest member. It saves memory when a value can be one of several types.

## Storage classes
- **auto:** default for local variables; lifetime is the block.
- **static:** retains its value between calls; initialized once; file-scope static is private to the file.
- **extern:** declares a variable defined elsewhere (global linkage).
- **register:** hints that the variable should be kept in a CPU register (a hint only).
**Exam tip:** Distinguish scope (where visible) from lifetime (when it exists) when comparing storage classes.

## Quick self-check
1. What is the base case of a recursion? — The terminating condition that stops further calls.
2. Size of a union with members `char c; int i; double d;`? — The size of `double` (largest member).
3. Which storage class keeps its value between function calls? — static.
