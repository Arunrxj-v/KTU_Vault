# Network Analysis And Synthesis (EET292) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Analysis asks what a given network does; synthesis asks which network realises a given response. This module covers the properties a driving-point function must have, how to test for them, and the classical Foster and Cauer realisations.

## Network functions
- Driving-point impedance or admittance Z(s), Y(s) are rational functions of s with real coefficients.
- Transfer functions H(s) = output/input; poles and zeros describe the response.
- For passive RLC networks, driving-point functions must be positive real.

## Positive real functions
A function F(s) is positive real if it has real coefficients, is real for real s, and satisfies Re F(s) ≥ 0 for Re s > 0.
- Necessary conditions: poles and zeros lie in the left half-plane (or on the jω axis in simple pairs), and residues at axis poles are real and positive.
- No pole or zero may lie in the right half-plane.

## Hurwitz polynomials
- A polynomial is Hurwitz if all roots have negative real parts.
- Test with the Routh array: no sign changes in the first column.
- A lossless (LC) reactance function is a ratio of even and odd Hurwitz polynomials.

**Exam tip:** For an LC impedance, poles and zeros are simple, lie on the jω axis, and interlace.

## Foster realisations
- Foster I: partial-fraction expansion of Z(s) - a series connection of parallel LC pairs.
- Foster II: partial-fraction expansion of Y(s) - a parallel connection of series LC pairs.
- The number of elements follows from the degree of the function.

## Cauer realisations
Continued-fraction expansion:
- Cauer I: expand Z(s) about s = ∞ - a ladder of series inductors and shunt capacitors.
- Cauer II: expand Z(s) about s = 0 - a ladder of series capacitors and shunt inductors.
- Realisation is not unique: the same function admits several networks.

## Quick self-check
1. State the positive-real condition. - A real rational function with real coefficients and non-negative real part in the right half-plane.
2. How do you test for a Hurwitz polynomial? - Form the Routh array and check for no sign changes in the first column.
3. Foster I versus Foster II? - Foster I expands Z (series of parallel LC); Foster II expands Y (parallel of series LC).
