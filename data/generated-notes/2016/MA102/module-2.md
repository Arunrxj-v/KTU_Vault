# Differential Equations (MA102) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module extends the theory of linear ODEs to non-homogeneous equations. The main tools are the particular integral (P.I.) with working rules for common right-hand sides, Legendre's linear equation, and the method of variation of parameters. These methods also model forced oscillations and electric circuits.

## Non-homogeneous linear ODEs and the particular integral

For \(y'' + p y' + q y = g(x)\), the general solution is

\[ y = y_c + y_p, \]

where \(y_c\) solves the homogeneous equation and \(y_p\) is any particular integral.

- The complementary function comes from the characteristic equation.
- The particular integral depends on the form of \(g(x)\).
- The solution is valid on intervals where \(p, q, g\) are continuous.

## Working rule for P.I. when \(g(x) = x^m\)

- Try \(y_p\) as a polynomial of degree \(m\): \(A_m x^m + \dots + A_0\).
- If \(0\) is a root of the characteristic equation of multiplicity \(r\), multiply the trial polynomial by \(x^r\).
- Substitute and compare coefficients to find the \(A_i\).

Example: for \(y'' - y = x\), try \(y_p = -(x)\) since \((d^2/dx^2 - 1)(-x) = x\).

**Exam tip:** Always check whether the trial form is already part of the complementary function; if so, multiply by \(x\).

## Working rule for P.I. when \(g(x) = e^{ax} V(x)\)

Use the exponential shift:

\[ \frac{1}{D^2 + pD + q}\, e^{ax} V(x) = e^{ax}\, \frac{1}{(D+a)^2 + p(D+a) + q}\, V(x). \]

- Shift the operator by \(a\), then integrate \(V\) with the reduced operator.
- If the reduced operator is a constant \(c\), the P.I. is \((e^{ax}/c)\int\dots\) for repeated factors.

## Working rule for P.I. when \(g(x) = x\,V(x)\)

Use the operator identity

\[ \frac{1}{f(D)}\big(xV(x)\big) = x\,\frac{1}{f(D)}V - \frac{f'(D)}{f(D)^2}V. \]

- This is a compact way to handle products without expanding.
- Alternative: use undetermined coefficients for polynomial times exponential.

## Homogeneous linear equations and P.I. of homogeneous equations

When \(g(x)\) itself solves the homogeneous equation, the usual trial form fails. Multiply the trial solution by \(x\) (or by \(x^r\) for multiplicity \(r\)).

- This is the resonance case in forced oscillations.
- It also explains the \(x e^{\lambda x}\) terms in repeated-root solutions.

## Legendre's linear equation

An equation of the form

\[ (ax+b)^2 y'' + p(ax+b)y' + qy = g(x) \]

is reduced by the substitution \(ax+b = e^t\), i.e. \(t = \ln(ax+b)\). Then \((ax+b)y' = a\,Dy\) and \((ax+b)^2y'' = a^2 D(D-1)y\), turning it into a constant-coefficient equation in \(t\).

**Exam tip:** After solving in \(t\), substitute back \(t=\ln(ax+b)\); forgetting this is a common loss of marks.

## Method of variation of parameters

For \(y'' + p y' + q y = g(x)\) with complementary solutions \(y_1, y_2\):

\[ y_p = -y_1\int \frac{y_2 g}{W}\,dx + y_2\int \frac{y_1 g}{W}\,dx, \]

with \(W = y_1 y_2' - y_2 y_1'\).

- Works for any continuous \(g(x)\), not just standard forms.
- Requires the coefficient of \(y''\) to be 1.
- Useful for forcing terms like \(\sec x\), \(\tan x\) or \(e^{x}/x\).

## Quick self-check

1. **What is the general solution of a non-homogeneous linear ODE?** \(y = y_c + y_p\), complementary function plus any particular integral.
2. **Why multiply the trial P.I. by \(x\)?** Because the trial form already solves the homogeneous equation; multiplication restores independence.
3. **When is variation of parameters preferred?** When the forcing term has no convenient standard form or is non-elementary.
