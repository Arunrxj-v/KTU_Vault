# Discrete Mathematics (PCCST205) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats proof by induction and the solution of recurrences. It covers weak and strong induction, recursive definitions and modelling, closed-form solutions of linear recurrences, and generating functions as a unified solving technique.

## Mathematical induction: weak and strong
Weak (ordinary) induction proves ∀n≥n₀ P(n) by:
1. **Base case:** P(n₀) is true.
2. **Inductive step:** assume P(k) and prove P(k+1).
Strong induction assumes P(n₀), ..., P(k) to prove P(k+1) - needed when the result depends on more than the previous case (e.g., prime factorization, Fibonacci identities).
- Example: 1+3+...+(2n-1) = n² - base n=1; step adds 2k+1 to k² giving (k+1)².
**Exam tip:** Write the base, the hypothesis and the step as three labelled parts; omitting the base case is the classic mistake.

## Recursive definitions and recurrence relations
A recursive definition builds objects from earlier ones: e.g., F(n) = F(n-1) + F(n-2), F(0)=0, F(1)=1.
- A recurrence relation expresses a sequence term in terms of previous terms; initial conditions fix the particular sequence.
- Recursion is the natural language for trees, strings, factorials and divide-and-conquer costs.
**Exam tip:** Always state the initial conditions - a recurrence without them has infinitely many solutions.

## Modeling with recurrence relations
Classic models:
- Compound interest: A_n = 1.05 A_(n-1) → A_n = A₀(1.05)^n.
- Rabbits/Fibonacci: F_n = F_(n-1) + F_(n-2).
- Tower of Hanoi: T_n = 2T_(n-1) + 1, T_1 = 1 → T_n = 2^n - 1.
- Bit strings without consecutive zeros: a_n = a_(n-1) + a_(n-2).
**Exam tip:** Define the term being counted, derive the recurrence case by case, and give initial values - the derivation is where marks lie.

## Solving linear recurrence relations
A linear homogeneous recurrence with constant coefficients: a_n = c₁a_(n-1) + ... + c_k a_(n-k).
- Solve the characteristic equation r^k = c₁r^(k-1) + ... + c_k; roots give the general solution.
- Distinct roots: a_n = α₁r₁^n + α₂r₂^n + ...; repeated root r: terms (α + βn)r^n.
- Example: Fibonacci F_n = F_(n-1)+F_(n-2) has r² = r+1, so F_n = (φ^n - ψ^n)/√5, with φ = (1+√5)/2.
- Nonhomogeneous: a_n = (homogeneous solution) + (a particular solution, guessed to match the forcing term, e.g., a constant for constant forcing); initial conditions determine the constants.
**Exam tip:** Show the characteristic equation, the general solution and the constants after applying initial conditions.

## Generating functions
For a sequence (a_n), the ordinary generating function is G(x) = Σ_{n≥0} a_n x^n.
- 1/(1-x) = Σx^n; 1/(1-x)² = Σ(n+1)x^n; the binomial series gives coefficients for (1+x)^k.
- Operations: multiplying by x shifts the sequence; adding/multiplying functions corresponds to sum/convolution of sequences.
- Useful for counting: coefficient of x^n in (1+x+x²+...) counts compositions, combinations with repetition etc.
**Exam tip:** Memorise the standard expansions - most solutions reduce to identifying one of them.

## Using generating functions to solve recurrences
Method:
1. Write G(x) = Σ a_n x^n.
2. Express G(x) using the recurrence and initial conditions to get an algebraic equation.
3. Solve for G(x) and expand in partial fractions.
4. Read off a_n as the coefficient of x^n.
Example: a_n = a_(n-1) + 1, a₀ = 0 gives G(x) = 1/(1-x)², so a_n = n.
**Exam tip:** Keep the coefficient extraction tidy; a partial-fraction mistake loses the final answer marks.

## Quick self-check
1. **What distinguishes strong from weak induction?** Strong induction assumes all previous cases P(n₀)...P(k), not just P(k).
2. **How do you solve a homogeneous recurrence?** From the characteristic equation and initial conditions.
3. **What is the generating function of the constant sequence 1,1,1,...?** 1/(1-x).
