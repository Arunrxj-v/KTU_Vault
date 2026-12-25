# C Programming (MR201) - Module 1
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces computer languages, the role of an operating system, and the structure of a C program. It also distinguishes system software from application software and compilers from assemblers.

## Computer languages
- Machine language: binary instructions executed directly by the CPU. It is fast but difficult to write and machine dependent.
- Assembly language: mnemonics such as MOV and ADD, translated by an assembler. It is still hardware specific.
- High-level language: C, C++, Java, Python. They are readable, portable and translated by a compiler or interpreter.

**Past KTU question:** Demonstrate the concept of high-level languages and list their advantages; illustrate machine languages and their limitations; differentiate compilers and assemblers.

Advantages of high-level languages: machine independence, easy debugging, shorter programs, structured constructs and library support.

## Operating system
An operating system is system software that manages hardware and provides services to programs. Functions include process management, memory management, file management, device management, security and a user interface.

**Past KTU question:** Define an operating system and explain its functions.

System software includes the operating system, compilers, assemblers and loaders. Application software includes editors, spreadsheets, browsers and user programs.

**Past KTU question:** Elucidate system software and application software with examples.

## Structure of a C program
A C program typically has:
1. Preprocessor directives, such as #include <stdio.h>.
2. Global declarations and function prototypes.
3. The main function, where execution starts.
4. User-defined functions.

```c
#include <stdio.h>
int main(void)
{
    printf("Hello\n");
    return 0;
}
```

**Past KTU question:** Draw the basic structure of C programming; explain the basic structure of a C program.

## Compiling and running
The source file (.c) passes through the preprocessor, the compiler (to assembly), the assembler (to object code) and the linker (to an executable). An interpreter executes statements one at a time, which helps debugging but is slower.

## Flowchart symbols and example
Oval: start/stop. Parallelogram: input/output. Rectangle: process. Diamond: decision. Arrows: flow. A flowchart for the larger of two numbers reads both values, compares A > B, and prints A or B accordingly.

**Past KTU question:** Draw a flowchart to find the larger of two numbers and explain the symbols used.

## Quick self-check
1. What does an assembler do? - Translates assembly language into machine code.
2. Where does execution of a C program begin? - At main().
3. Name two functions of an operating system. - Process management and memory management.
