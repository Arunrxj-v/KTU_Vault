# Differential Equations (MA102) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module studies homogeneous linear ordinary differential equations: when their initial value problems have unique solutions, how second-order equations behave, and how constant-coefficient equations of any order are solved. It also introduces the Wronskian as a test for linear independence of solutions. These ideas are the foundation for the non-homogeneous methods in Module 2.

## Existence and uniqueness of solutions

For the initial value problem \(y' = f(x, y)\), \(y(x_0) = y_0\), a unique solution exists in some interval around \(x_0\) if \(f\) and \(\partial f/\partial y\) are continuous there (Picard–Lindelöf theorem).

- Continuity of \(f\) alone guarantees existence (Peano), but uniqueness needs the Lipschitz condition on \(y\).
- The solution may fail to be unique where \(\partial f/\partial y\) blows up, e.g. \(y' = \sqrt{y}\), \(y(0)=0\), which has both \(y=0\) and \(y=x^2/4\).
- Uniqueness is local: the interval of validity is limited by where the coefficients stay continuous.

**Exam tip:** State the two hypotheses (continuity of \(f\) and of \(\partial f/\partial y\)) explicitly; questions often ask you to identify where a given IVP is guaranteed unique.

## Homogeneous linear ODEs of second order

A second-order linear homogeneous equation has the form

\[ y'' + p(x)\,y' + q(x)\,y = 0. \]

- **Superposition:** if \(y_1\) and \(y_2\) are solutions, so is \(c_1 y_1 + c_2 y_2\).
- A **general solution** is \(c_1 y_1 + c_2 y_2\) with \(y_1, y_2\) linearly independent.
- Two functions are linearly dependent only if one is a constant multiple of the other.

## Homogeneous linear ODEs with constant coefficients

For \(y'' + ay' + by = 0\), substitute \(y=e^{\lambda x}\) to get the characteristic equation \(\lambda^2 + a\lambda + b = 0\).

- **Distinct real roots** \(\lambda_1 \neq \lambda_2\): \(y = c_1 e^{\lambda_1 x} + c_2 e^{\lambda_2 x}\).
- **Repeated root** \(\lambda\): \(y = (c_1 + c_2 x)e^{\lambda x}\).
- **Complex roots** \(\alpha \pm i\beta\): \(y = e^{\alpha x}(c_1 \cos \beta x + c_2 \sin \beta x)\).

Tiny example: \(y'' - y = 0\) gives \(\lambda^2 - 1 = 0\), so \(y = c_1 e^{x} + c_2 e^{-x}\).

**Exam tip:** Always write the characteristic equation first; the three root cases are the most commonly examined pattern.

## Wronskian

The Wronskian of two differentiable functions is

\[ W(y_1, y_2) = y_1 y_2' - y_2 y_1'. \]

- If \(W \neq 0\) somewhere, the functions are linearly independent.
- For solutions of \(y'' + p y' + q y = 0\), \(W \neq 0\) everywhere (or nowhere), and \(W = C e^{-\int p\,dx}\) (Abel's formula).
- \(W = 0\) identically for dependent solutions.

## Homogeneous linear ODEs with constant coefficients (higher order)

For \(y^{(n)} + a_{n-1} y^{(n-1)} + \cdots + a_0 y = 0\), factor the characteristic polynomial.

- Each distinct real root contributes \(e^{\lambda x}\); a root of multiplicity \(m\) contributes \(e^{\lambda x}, x e^{\lambda x}, \dots, x^{m-1}e^{\lambda x}\).
- Complex conjugate pairs contribute \(e^{\alpha x}\cos\beta x\) and \(e^{\alpha x}\sin\beta x\), with multiplicity handled by multiplying by powers of \(x\).
- The general solution is a linear combination of all \(n\) basis functions.

**Exam tip:** For free oscillations of a mass–spring system, the damping ratio determines whether roots are real, repeated or complex; connect the math to the over-damped, critically damped and under-damped cases.

## Quick self-check

1. **When is an IVP \(y'=f(x,y)\), \(y(x_0)=y_0\) guaranteed a unique solution?** When \(f\) and \(\partial f/\partial y\) are continuous near \((x_0,y_0)\).
2. **What is the general solution of \(y''-4y=0\)?** \(y=c_1 e^{2x}+c_2 e^{-2x}\).
3. **What does a non-zero Wronskian prove?** That the two solutions are linearly independent (and form a fundamental set).
