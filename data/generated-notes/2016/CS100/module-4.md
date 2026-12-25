# Computer Programming (CS100) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats functions - the primary tool for decomposing a program into reusable pieces. It covers defining functions with prototypes, the two parameter-passing mechanisms (by value and by reference), pointers to functions, and recursion. Understanding the call stack and parameter passing is essential for writing correct C programs and for later data-structure work.

## Functions - definition and prototype
A function is a named block of code that performs a task and optionally returns a value.

- Form: `return_type name(parameter list) { body }` - e.g. `int add(int a, int b) { return a + b; }`.
- A prototype declares the interface before use: `int add(int, int);` - it lets the compiler check argument count and types.
- `void` return type means no value is returned; `return` exits immediately.
- Local variables inside a function have automatic storage by default.
- Functions make code modular, reusable and easier to test; a C program is essentially a collection of functions starting at `main`.

**Exam tip:** Explain why prototypes are needed in C (implicit declarations are unsafe), and differentiate declaration vs definition.

## Call by value and call by reference
C passes all arguments by value; "reference" is simulated with pointers.

- Call by value: the function receives copies - modifications do not affect the caller's variables: `void f(int x) { x = 10; }`.
- Call by reference: pass addresses - the function modifies the originals through pointers: `void f(int *x) { *x = 10; }` called as `f(&a)`.
- Arrays are effectively passed by reference because the array name decays to a pointer to the first element.
- Classic example: swapping two variables requires pointers - `swap(int *a, int *b)`.

**Exam tip:** The swap program is the standard illustration - write it in both versions and explain the difference in output.

## Pointer to a function
A function name also denotes an address, so pointers can hold it.

- Declaration: `int (*fp)(int, int);` - `fp` is a pointer to a function taking two ints and returning an int.
- Assign: `fp = add;` then call `fp(2, 3)` or `(*fp)(2, 3)`.
- Uses: callback mechanisms, passing comparison functions to generic sort routines (like `qsort`), and arrays of function pointers for menu-driven programs.
- Example: `void (*ops[3])(void) = {menu1, menu2, menu3};` then `ops[choice]();`.

**Exam tip:** Note the parentheses in `int (*fp)(int)` - without them `int *fp(int)` is a function returning an int pointer.

## Recursive functions
A recursive function calls itself with a smaller version of the problem, until a base case stops the chain.

- Two required parts: a base case and a recursive case that moves toward it.
- Factorial: `int fact(int n) { return n <= 1 ? 1 : n * fact(n - 1); }`.
- Fibonacci: `int fib(int n) { return n < 2 ? n : fib(n-1) + fib(n-2); }` - exponential without memoization.
- Towers of Hanoi: move n-1 disks, move the largest, move n-1 again - 2^n - 1 moves.
- Each call consumes stack space; deep recursion can overflow the stack, and recursion is often less efficient than iteration for simple loops.

**Exam tip:** Always identify the base case and draw the recursion tree for `fib(4)` - it shows why the naive version is slow.

## Quick self-check
1. What does call by value mean in C? - The function gets copies of the arguments, so changes inside do not affect the caller's variables.
2. Difference between `int *f(int)` and `int (*f)(int)`? - The first is a function returning an int pointer; the second is a pointer to a function taking and returning an int.
3. What happens without a base case in recursion? - Infinite recursive calls until stack overflow.
