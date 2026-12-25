# Differential Equations (MA102) - Module 6

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module solves the one-dimensional heat conduction equation by separation of variables. It treats the insulated rod with zero-temperature ends and with non-zero-temperature ends, showing how Fourier series enter the solution through the initial temperature distribution.

## The equation of heat conduction

For a thin rod with no internal heat generation,

\[ \frac{\partial u}{\partial t} = \alpha^2 \frac{\partial^2 u}{\partial x^2}, \qquad \alpha^2 = \frac{k}{\rho c_p}, \]

where \(k\) is thermal conductivity, \(\rho\) density and \(c_p\) specific heat.

- \(u(x,t)\) is the temperature at position \(x\) and time \(t\).
- The equation is parabolic: the temperature smooths out as time increases.
- Steady state solutions satisfy \(u_{xx}=0\), giving a linear temperature profile.

## One-dimensional heat transfer equation

Separation \(u = X(x)T(t)\) gives

\[ \frac{X''}{X} = \frac{T'}{\alpha^2 T} = -k^2, \]

so \(X'' + k^2 X = 0\) and \(T' + \alpha^2 k^2 T = 0\), hence \(T = C e^{-\alpha^2 k^2 t}\).

- Heat solutions decay in time, unlike wave solutions which oscillate.
- Boundary conditions on \(x\) fix the allowed values of \(k\).
- The initial condition \(u(x,0)=f(x)\) fixes the coefficients.

**Exam tip:** Unlike the wave equation, the heat equation needs only one initial condition (the temperature) because it is first order in time.

## A long insulated rod with ends at zero temperatures

Boundary conditions \(u(0,t)=u(L,t)=0\), initial \(u(x,0)=f(x)\).

1. \(X = B \sin\frac{n\pi x}{L}\) with \(k = n\pi/L\).
2. \(T_n = C_n e^{-(\alpha n\pi/L)^2 t}\).
3. Superpose: \(u(x,t) = \sum_{n=1}^{\infty} b_n \sin\frac{n\pi x}{L}\, e^{-(\alpha n\pi/L)^2 t}\).
4. Match the initial condition: \(b_n = \frac{2}{L}\int_0^L f(x)\sin\frac{n\pi x}{L}dx\).

As \(t \to \infty\), \(u \to 0\): the rod cools to the endpoint temperature.

## A long insulated rod with ends at non-zero temperatures

If \(u(0,t)=u_1\) and \(u(L,t)=u_2\), write

\[ u(x,t) = u_s(x) + v(x,t), \]

where the steady state is \(u_s(x) = u_1 + (u_2-u_1)\frac{x}{L}\) and \(v\) satisfies the heat equation with zero boundary conditions. Then \(v\) is solved as above with initial condition \(v(x,0) = f(x) - u_s(x)\).

- This splitting is the standard way to handle inhomogeneous boundary conditions.
- As \(t\to\infty\), \(u \to u_s(x)\), the linear profile.
- The transient \(v\) decays exponentially.

**Exam tip:** If the problem says "ends at non-zero temperatures", show the steady-state subtraction explicitly; skipping it is the most common mistake.

## Quick self-check

1. **Why does the heat solution contain exponentials in \(t\) rather than sines and cosines?** Because \(T' + \alpha^2k^2T=0\) has the decaying solution \(e^{-\alpha^2 k^2 t}\).
2. **How are inhomogeneous boundary conditions handled?** Subtract a steady-state solution linear in \(x\) and solve the homogeneous problem for the transient.
3. **What determines the coefficients \(b_n\)?** The initial temperature distribution \(f(x)\) expanded as a Fourier sine series.
