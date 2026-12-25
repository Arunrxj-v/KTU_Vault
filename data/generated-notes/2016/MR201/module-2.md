# C Programming (MR201) - Module 2
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Control structures decide the order in which statements execute. This module covers conditional statements, loops, jump statements, and the small programs that KTU commonly asks: checking a positive number, voting eligibility, and printing natural numbers.

## Operators and expressions
Arithmetic (+ - * / %), relational (== != < > <= >=), logical (&& || !), assignment (=), increment and decrement (++ --), bitwise and conditional (?:). Integer division truncates: 7/2 is 3, while 7.0/2 is 3.5.

**Exam tip:** Do not confuse assignment = with equality ==. `if (x = 5)` assigns and is always true; `if (x == 5)` compares.

## Conditional statements
```c
if (condition) { statements }
else if (condition) { statements }
else { statements }
```
Nested if-else chains choose among many alternatives. The switch statement is cleaner for matching an integer or character constant:
```c
switch (choice) {
case 1: printf("one"); break;
default: printf("other");
}
```
The break statement exits a loop or switch; continue skips to the next iteration; goto jumps to a label.

**Past KTU question:** Explain briefly the structure and functions of if and if-else, break and goto.

## Programs with conditions
```c
// display a number if it is positive
int n; scanf("%d", &n);
if (n > 0) printf("%d is positive", n);

// voting eligibility
if (age >= 18) printf("Eligible to vote");
else printf("Not eligible");
```
**Past KTU question:** Develop a program to display a number if it is positive; develop a program to check whether a person is eligible for voting.

## Loops
- while: tests the condition before each iteration; may run zero times.
- do-while: tests after the body; runs at least once.
- for: initialization, condition and update in one line.

```c
for (i = 1; i <= 50; i++) sum += i;   // sum of first 50 numbers
while (n > 0) { digit = n % 10; n /= 10; } // digits of a number
```

**Past KTU question:** Differentiate while and do-while statements; write a program to print the message ***ROBOTICS*** The Future is Here.

Difference: while checks first (entry controlled), do-while checks last (exit controlled), so do-while always executes its body once.

## Nested loops and patterns
A pattern such as printing 1 2 3 ... in rows uses an outer loop for rows and an inner loop for columns. For a triangle of stars, the inner loop runs from 1 to the row number.

## Quick self-check
1. Which loop always executes at least once? - do-while.
2. What does break do inside a loop? - Terminates the loop immediately.
3. What is the result of 5/2 in C with integers? - 2.
