# C Programming (MR201) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Functions break a program into reusable pieces, and recursion is a function calling itself. This module also covers argument passing, return types, storage classes and preprocessor directives.

## Functions
A function definition has a return type, a name, a parameter list and a body:
```c
int add(int a, int b) { return a + b; }
```
It must be declared (prototype) before use: `int add(int, int);`. Arguments are passed by value in C, so the function receives copies. To change a caller's variable, pass its address and use a pointer parameter.

- Function with return type and arguments: `int square(int x);`
- Function with return type and no arguments: `int readNumber(void);`
- Void function with arguments: `void display(int x);`
- Void and parameterless: `void menu(void);`

**Past KTU question:** Explain void and parameter-less functions in C with examples; illustrate functions with return type and arguments.

## Recursion
Recursion is a function that calls itself with a smaller input, until a base case stops it. Every recursive function needs a base case, a recursive call, and progress towards the base case.

```c
int fact(int n) {
    if (n <= 1) return 1;      // base case
    return n * fact(n - 1);    // recursive case
}
```
The call stack stores each pending call, so recursion costs memory and can overflow for large n. A trace for fact(4): 4 x fact(3) -> 4 x 3 x fact(2) -> ... -> 24.

**Past KTU question:** Elucidate recursion and give an example; how does recursion work in C; write a program to print the first 50 natural numbers using recursion.

```c
void printNatural(int n) {
    if (n == 0) return;
    printNatural(n - 1);
    printf("%d ", n);
}
```

## Storage classes
- auto: local, default for block variables, lifetime of the block.
- register: hint to keep in a CPU register; cannot take its address.
- static: retains its value between calls, initialised once; file scope for globals.
- extern: declares a global defined elsewhere.

```c
void counter(void) { static int c = 0; c++; printf("%d", c); }
```
Each call prints an increasing number because static c keeps its value.

**Past KTU question:** Elucidate auto and extern storage classes with examples.

## Preprocessor
Directives begin with # and are handled before compilation: #include, #define, #ifdef/#ifndef/#endif, and macros.
```c
#define PI 3.14159
#define SQUARE(x) ((x)*(x))
```
They save typing and support conditional compilation, but macros have no type checking, so parentheses are essential.

**Past KTU question:** What are the needs of C pre-processors?

## Quick self-check
1. What stops recursion? - The base case.
2. Which storage class keeps its value between calls? - static.
3. How are arguments passed in C? - By value (copies), unless pointers are passed.
