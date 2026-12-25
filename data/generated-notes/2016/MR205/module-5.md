# Science Of Measurement (MR205) - Module 5
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Surface metrology describes the texture of a manufactured surface, and finishing instruments use stylus or optical methods to measure it. This module covers roughness parameters, stylus instruments and optical comparators.

## Surface texture
- Roughness: fine, closely spaced irregularities caused by the cutting process.
- Waviness: longer-wavelength deviations caused by vibration or tool deflection.
- Lay: the direction of the predominant surface pattern.
- Flaws: isolated defects such as scratches or pits.

Parameters: Ra (arithmetic mean deviation from the mean line), Rz (ten-point height), Rq (root mean square), Rt (maximum peak-to-valley), and cut-off length. Ra is the most common, but it does not distinguish sharp peaks from gentle ones.

**Past KTU question:** Write short notes on slip gauges, tracer profilograph and surface texture.

## Stylus instruments
A diamond stylus (tip radius about 2-10 micrometres) is drawn across the surface at constant speed. The vertical movement is converted into an electrical signal by an inductive or piezoelectric pickup, amplified, filtered to remove waviness, and recorded or analysed. The datum may be a skid (mechanical) or a precision guide (electronic).

- Tracer profilograph: records the surface profile continuously on a chart; it shows the form and roughness together.
- Tomlinson surface meter: the specimen moves under a fixed hardened steel ball, and a diamond stylus on a light lever transmits motion to a smoked glass plate, scratching a magnified trace.
- Taylor Hobson Talysurf: a modern stylus instrument with a razor-edge datum and electronic amplification, giving Ra, Rz and the recorded profile.

**Past KTU question:** With a neat figure, explain the working of the Tomlinson surface meter; explain the Taylor Hobson Talysurf instrument with a sketch.

**Exam tip:** State the three stages of any surface meter: pickup, amplification and recording/display.

## Optical methods
Optical interferometry compares the surface with a reference optical flat. A light band pattern forms; each band corresponds to a height change of half a wavelength (about 0.3 micrometre for sodium light). It measures very fine finishes without contact.

## Interdisciplinary questions in the supplied bank
The supplied question bank also contains a set of C programming questions, probably from a companion course. They are listed here for completeness, with a one-line answer each:
- **Past KTU question:** Compiler, assembler and interpreter - a compiler translates the whole program, an assembler translates assembly language, an interpreter executes line by line.
- **Past KTU question:** Assignment versus equality operator - `=` stores a value, `==` compares two values.
- **Past KTU question:** Sum of digits of a number - repeatedly take n % 10 and add it to a total, then n = n / 10.
- **Past KTU question:** Structure versus union - a structure gives every member its own memory, a union shares one memory area.
- **Past KTU question:** Length of a string without string functions - count characters until the terminating '\0'.
- **Past KTU question:** Recursion with an example - a function calls itself with a smaller input, e.g. factorial(n) = n * factorial(n - 1).
- **Past KTU question:** Address-of and value-of operators in pointers - `&x` gives the address, `*p` gives the value at that address.
- **Past KTU question:** Arithmetic operators in Python - +, -, *, /, //, %, ** with examples such as 7 // 2 = 3 and 7 % 2 = 1.
- **Past KTU question:** Data types in C - int, float, double, char and their modifiers, plus derived types such as arrays and pointers.
- **Past KTU question:** Algorithm and flowchart for leap year - a year is a leap year if divisible by 4 but not 100, or divisible by 400.
- **Past KTU question:** Prime number program - test divisibility up to the square root of n.
- **Past KTU question:** 12-hour to 24-hour time conversion - add 12 to the hour for PM, except for 12 AM (0) and 12 PM (12).
- **Past KTU question:** while versus do-while - while tests before the body, do-while tests after it.
- **Past KTU question:** Structure of a C program - preprocessor directives, declarations, main(), and user-defined functions.
- **Past KTU question:** Read a matrix and check whether it is symmetric - compare m[i][j] with m[j][i] for every pair.

## Quick self-check
1. What is Ra? - The arithmetic mean deviation of the profile from its mean line.
2. What does the cut-off length separate? - Roughness from waviness.
3. What does one interference band indicate in height? - Half a wavelength.
