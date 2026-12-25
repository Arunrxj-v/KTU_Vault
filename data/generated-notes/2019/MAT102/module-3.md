# Vectorcalculus , Differential Equations And Transforms (MAT102) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats ordinary differential equations: homogeneous linear second-order equations, the superposition principle, constant-coefficient solutions and Euler-Cauchy equations, then non-homogeneous equations solved by undetermined coefficients and variation of parameters, including higher-order equations.

## Homogeneous Linear Second-Order ODEs
The equation y″ + p(x)y′ + q(x)y = 0 has the form L[y] = 0 for the linear operator L.
- **Superposition principle:** if y₁ and y₂ are solutions, so is c₁y₁ + c₂y₂.
- A **general solution** is y = c₁y₁ + c₂y₂, where y₁, y₂ form a fundamental set (Wronskian W ≠ 0).
- **Existence and uniqueness** (without proof): with p, q continuous on an interval containing x₀, the IVP with y(x₀), y′(x₀) has exactly one solution on that interval.

## Constant-Coefficient Homogeneous Equations
For ay″ + by′ + cy = 0, solve the characteristic equation **ar² + br + c = 0**:
- Distinct real roots r₁, r₂: y = c₁e^{r₁x} + c₂e^{r₂x}.
- Repeated root r: y = (c₁ + c₂x)e^{rx}.
- Complex roots α ± iβ: y = e^{αx}(c₁ cos βx + c₂ sin βx).
Example: y″ + 4y′ + 2.5y = 0 gives r = −2 ± i√1.5 - a decaying oscillation.

## Euler-Cauchy Equations (Second Order)
For ax²y″ + bxy′ + cy = 0 (x > 0), substitute x = eᵗ or y = xᵐ to get the auxiliary equation
**a m(m − 1) + b m + c = 0.**
Real distinct m: y = c₁x^{m₁} + c₂x^{m₂}; repeated m: y = (c₁ + c₂ ln x)xᵐ; complex m = α ± iβ: y = xᵅ(c₁ cos(β ln x) + c₂ sin(β ln x)).

## Non-Homogeneous Equations
The general solution is **y = y_c + y_p**, with y_c the complementary solution of the homogeneous equation and y_p any particular solution of L[y] = g(x).

## Method of Undetermined Coefficients
Guess y_p according to g(x):
- Polynomial of degree n: try a polynomial of degree n.
- e^{kx}: try A e^{kx}; multiply by x if k is a root of the characteristic equation (x² for a double root).
- sin ax or cos ax: try A sin ax + B cos ax.
- Products/sums: combine the corresponding guesses.
Then substitute and match coefficients. Valid when g is a polynomial times e^{kx}, sin ax or cos ax.

Example: y″ + 4y′ + 4y = x² + e^{−x}cos x: y_p = (Ax² + Bx + C) + e^{−x}(D cos x + E sin x).

## Method of Variation of Parameters
For y″ + p y′ + q y = g, with y₁, y₂ fundamental solutions,
**y_p = −y₁ ∫ (y₂ g / W) dx + y₂ ∫ (y₁ g / W) dx**, where W = y₁y₂′ − y₁′y₂.
It works for any continuous g, including sec x, tan x and other functions not handled by undetermined coefficients.

## Higher-Order Equations
Homogeneous: characteristic equation of degree n; each factor contributes as in the second-order case (repeated roots give xⁿ factors; complex pairs give exponentials times sinusoids). Non-homogeneous: add y_p by undetermined coefficients (for suitable g) or variation of parameters.

**Exam tip:** For non-homogeneous equations always find y_c first, then y_p - and never forget to add them.

## Quick self-check
1. *What does the superposition principle say?* - Linear combinations of solutions of a homogeneous linear ODE are also solutions.
2. *What is the form of y_c for a repeated root r?* - (c₁ + c₂x)e^{rx}.
3. *When is variation of parameters preferred?* - When g(x) does not have the special form needed by undetermined coefficients, e.g. sec x.
