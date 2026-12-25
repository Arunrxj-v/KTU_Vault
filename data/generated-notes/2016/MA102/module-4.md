# Differential Equations (MA102) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module introduces partial differential equations (PDEs): how they are formed, how first-order linear PDEs are solved by Lagrange's method, and how linear PDEs with constant coefficients are handled, including particular integrals for common right-hand sides. These techniques are prerequisites for the wave and heat equations in Modules 5 and 6.

## Introduction to partial differential equations and formation of PDE

A PDE involves partial derivatives of an unknown function of two or more variables, e.g. \(u_x + u_y = 0\).

- PDEs are classified by order and linearity.
- They are formed either by eliminating arbitrary constants from a relation \(\phi(x,y,z,a,b)=0\), or by eliminating arbitrary functions \(F(u,v)=0\).
- Eliminating two constants gives a first-order PDE; eliminating \(n\) constants generally gives an \(n\)-th order PDE.

Example: \(z = ax + by + ab\) gives \(z = xz_x + yz_y + z_x z_y\) after eliminating \(a, b\).

## Lagrange's method for first-order linear PDEs

The linear first-order PDE

\[ P p + Q q = R, \quad p = z_x,\ q = z_y, \]

is solved by forming the subsidiary (auxiliary) equations

\[ \frac{dx}{P} = \frac{dy}{Q} = \frac{dz}{R}. \]

- Find two independent integrals \(u = c_1\), \(v = c_2\).
- The general solution is \(\phi(u, v) = 0\) or \(u = f(v)\).
- Use combinations of the ratios when direct integration is hard.

**Exam tip:** Always verify your solution by differentiating it implicitly and recovering \(Pp+Qq=R\).

## Linear PDE with constant coefficients

For an equation written as \(f(D, D')z = g(x,y)\), with \(D = \partial_x\), \(D' = \partial_y\):

- The **complementary function** solves \(f(D,D')z = 0\) by treating it as an algebraic polynomial in \(m\) where \(D' = m\).
- For repeated factors \((D-mD')^r\), multiply by \(x^r\) (or \((x+y)^r\) for the equal-root case).
- The general solution is \(z = \text{CF} + \text{PI}\).

Example: \((D^2 - D'^2)z = 0\) gives roots \(m = \pm 1\), so \(z = \phi_1(y+x) + \phi_2(y-x)\).

## Shorter method for PI when \(g(x,y) = f(ax+by)\)

If the right side depends only on \(ax+by\), put \(u = ax+by\) and replace \(D \to a\), \(D' \to b\) in the operator:

\[ \text{PI} = \frac{1}{f(a,b)}\int\!\!\int f(u)\,du\,du \]

(repeat the integration once for each factor of the operator in \(u\)). If \(f(a,b)=0\), multiply by \(u\) and differentiate the operator with respect to \(u\) as many times as needed.

## Method for PI when \(g(x,y) = x^m y^n\)

Expand the reciprocal operator in powers of \(D\) and \(D'\) (binomial series), since powers like \(D^k x^m\) vanish beyond a finite order:

\[ \frac{1}{f(D,D')}x^m y^n = f^{-1}(D,D')\,x^m y^n \]

keeping only terms whose derivatives of \(x^m y^n\) are nonzero. Example: \(\frac{1}{D+D'}x^2y\) expands as \(\frac{1}{D}(1 - D'/D + \dots)x^2y\).

**Exam tip:** When \(f(0,0)=0\), factor out the lowest power of \(D\) or \(D'\) first, then expand.

## Method for PI when \(g(x,y) = e^{ax+by}V(x,y)\)

Use the exponential shift:

\[ \frac{1}{f(D,D')}e^{ax+by}V = e^{ax+by}\frac{1}{f(D+a, D'+b)}V. \]

- If the shifted operator is constant, simply divide by it.
- If not, apply the remaining operator to \(V\) using the previous methods.

## Quick self-check

1. **What is the subsidiary system in Lagrange's method?** \(\frac{dx}{P}=\frac{dy}{Q}=\frac{dz}{R}\).
2. **How do you get the CF of \(f(D,D')z=0\)?** Solve \(f(1,m)=0\) and combine arbitrary functions of \(y+mx\), with multiplicity handled by extra factors of \(x\).
3. **What do you do when \(f(a,b)=0\) in the \(f(ax+by)\) rule?** Multiply by \(u\) and divide by the derivative of the operator with respect to \(u\).
