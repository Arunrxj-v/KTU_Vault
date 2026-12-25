# PROGRAMMING IN C (EST102) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module is about decomposing programs: functions (including recursion and arrays as parameters), macros, command-line arguments, structures and unions for grouping data, and storage classes that control a variable's lifetime and scope.

## Functions
```c
int add(int a, int b);      /* prototype */
int main(void) {
    int s = add(3, 4);     /* call */
    return 0;
}
int add(int a, int b) {    /* definition */
    return a + b;
}
```
- **Definition** gives the body; **prototype** declares the return type and parameter types before use; **call** transfers control with arguments.
- **Parameter passing** in C is *by value*: the function receives copies. To modify the caller's variable, pass its address and use a pointer parameter.
- **Recursion:** a function calling itself, with a base case:
```c
int fact(int n) { return (n <= 1) ? 1 : n * fact(n-1); }
```
- **Passing an array to a function** actually passes a pointer to its first element: `void show(int a[], int n)`.

## Macros
```c
#define PI 3.14
#define SQUARE(x) ((x) * (x))
```
Macros are processed by the preprocessor - textual substitution before compilation. Parenthesise arguments and the whole expression to avoid precedence bugs (`SQUARE(a+b)` without brackets would expand wrongly). Macros avoid function-call overhead but have no type checking and can be hard to debug.

## Command-line arguments
```c
int main(int argc, char *argv[]) {
    /* argc = number of arguments incl. program name */
    /* argv[0] = program name, argv[1]... = arguments */
}
```
Running `./sum 3 4` gives argc = 3, argv[1]="3", argv[2]="4"; convert with `atoi` or `strtol`.

## Structures
```c
struct student {
    char name[30];
    int roll;
    float marks;
};
struct student s1 = {"Ammu", 12, 78.5}, class[60];
s1.marks = 90;             /* member access */
struct student *p = &s1;
printf("%s", p->name);      /* pointer access */
```
- **Array of structures:** a convenient table of records.
- **Passing structure to function:** by value (a copy) or by pointer (efficient and allows modification).

## Union
```c
union value {
    int i;
    float f;
    char c;
};
```
All members share the same memory, so a union holds one value at a time; its size is that of the largest member. Unions save memory and are used in variants, protocol buffers and type punning.

## Storage classes
| Class | Keyword | Scope | Lifetime | Default |
|---|---|---|---|---|
| Automatic | `auto` (default) | block | until block exits | garbage |
| Static | `static` | file/block | whole program | zero |
| External | `extern` | global | whole program | zero |
| Register | `register` | block | block | garbage |

```c
void counter(void) {
    static int n = 0;   /* keeps its value between calls */
    n++;
}
```
`static` at file scope gives internal linkage; at block scope it gives a persistent variable. `extern` declares a variable defined elsewhere. `register` is a hint to keep the variable in a CPU register.

**Exam tip:** Distinguish `static` inside a function (persistent) from `static` at file level (private to the file); questions often mix them up.

## Quick self-check
1. **Why does C pass arrays by reference but scalars by value?** An array name decays to a pointer to its first element, so the function can modify the original array; a scalar is copied.
2. **What is the size of a union with `int`, `float`, `char` members?** The size of its largest member (usually 4 bytes for `int`/`float`).
3. **What does a `static` local variable do?** It is initialised once and retains its value between function calls.
