# Computer Programming in C++ (CH307) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the building blocks of C++ expressions and control flow: operators and their precedence, decision statements, loops, and arrays. These constructs appear in almost every program, so small program-writing questions are common.

## Operators and precedence
C++ operators fall into groups:
- **Arithmetic:** +, -, *, /, % (integer remainder).
- **Relational:** <, <=, >, >=, ==, !=.
- **Logical:** &&, ||, !.
- **Bitwise:** &, |, ^, ~, <<, >>.
- **Assignment:** =, +=, -=, *=, /=, %=.
- **Increment/decrement:** ++, -- (prefix and postfix).
- **Conditional (ternary):** `a > b ? a : b`.
- **Others:** sizeof, comma, member access (.), pointer-to-member (->), scope resolution (::), cast operators.

Precedence and associativity:
- `::` highest, then member access, postfix `++`, unary operators, `* / %`, `+ -`, shifts, relational, equality, bitwise, logical, conditional, assignment (right associative), comma.
- Precedence decides which operator binds first; associativity decides order among equal operators.
- Example: `x = 2 + 3 * 4` gives 14, not 20.
- Use parentheses to make intent clear.

**Past KTU question:** Give the significance of giving precedence to operators.
**Past KTU question:** List any five non-arithmetic operators.

**Exam tip:** name five non-arithmetic operators as relational, logical, bitwise, assignment and conditional.

## Decision statements
`if`, `if-else`, `else if` ladder and `switch-case`.

Grade example:
```cpp
int marks; cin >> marks;
if (marks >= 80) cout << "A";
else if (marks >= 60) cout << "B";
else if (marks >= 40) cout << "C";
else cout << "Fail";
```
**Past KTU question:** Use if-else-else if to display the grade of a student on entering the marks.

Conditional operator example:
```cpp
int a, b; cin >> a >> b;
cout << (a > b ? "a is larger" : "b is larger");
```
**Past KTU question:** Write a C++ program to implement the concept of conditional operator.

## Loops
- `while` - test before body.
- `do-while` - test after body (runs at least once).
- `for` - initialisation, condition, update.
- `break` and `continue` alter flow.

Factorial using while:
```cpp
int n, f = 1; cin >> n;
while (n > 0) { f *= n; n--; }
cout << f;
```
**Past KTU question:** Write a C++ program to find the factorial of a number using while loop.

Sum of digits of a three-digit number:
```cpp
int n = 123, sum = 0;
while (n > 0) { sum += n % 10; n /= 10; }
cout << sum; // 6
```
**Past KTU question:** Write a program to find the sum of individual digits of a 3 digit number.

## Arrays
An array stores a fixed number of elements of the same type in contiguous memory; indices start at 0.
```cpp
int n; cin >> n;
int a[n]; // or int* a = new int[n] for dynamic size
for (int i = 0; i < n; i++) cin >> a[i];
for (int i = 0; i < n; i++) cout << a[i] << " ";
```
**Past KTU question:** Write a C++ program to store and display integer values collected from the user in an array of user defined size.

Key points: bounds are not checked by the language, so out-of-range indexing is undefined behaviour; `std::vector` is the safer modern choice.

## Quick self-check
1. Evaluate `x = 10 - 3 * 2 + 4 / 2`.
   - 10 - 6 + 2 = 6.
2. Which loop always executes at least once?
   - do-while.
3. What is the index of the last element of `int a[10]`?
   - 9.
