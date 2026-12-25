# Differential Equations (MA102) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module solves the one-dimensional wave equation, which models a vibrating stretched string. The method of separation of variables reduces the PDE to two ODEs, and boundary plus initial conditions determine the coefficients of the resulting Fourier series.

## Method of separation of variables

Assume a product solution \(u(x,t) = X(x)T(t)\), substitute into the PDE, and divide to separate the variables into terms depending only on \(x\) and only on \(t\).

- Both sides must equal a separation constant, say \(-k^2\) or \(k^2\).
- Boundary conditions determine which sign of the constant gives non-trivial solutions.
- Each resulting ODE is solved with standard methods.

**Exam tip:** Choose the sign of the separation constant so the boundary conditions admit non-zero solutions; otherwise you get only the trivial solution.

## The wave equation

The one-dimensional wave equation is

\[ \frac{\partial^2 u}{\partial t^2} = c^2 \frac{\partial^2 u}{\partial x^2}, \qquad c^2 = \frac{T}{\rho}, \]

where \(T\) is the tension and \(\rho\) the mass per unit length.

- \(c\) is the wave speed, with dimensions length/time.
- The equation is hyperbolic and admits the general solution \(u = f(x-ct) + g(x+ct)\) (d'Alembert's form).
- The separation solution uses \(X'' + k^2 X = 0\) and \(T'' + c^2k^2T=0\).

## Vibrations of a stretched string

For a string of length \(L\) fixed at both ends:

\[ u(0,t)=u(L,t)=0,\qquad u(x,0)=f(x),\qquad u_t(x,0)=g(x). \]

- The normal modes are \(u_n = \sin\frac{n\pi x}{L}\left(A_n\cos\frac{n\pi c t}{L} + B_n\sin\frac{n\pi c t}{L}\right)\).
- The fundamental frequency is \(\frac{\pi c}{L}\); higher modes are multiples of it.
- The initial shape \(f\) gives the \(A_n\) coefficients; the initial velocity \(g\) gives the \(B_n\).

## Solutions of the one-dimensional wave equation using separation of variables

Formal procedure:

1. Set \(u = X(x)T(t)\) and obtain \(X''/X = T''/(c^2T) = -k^2\).
2. Solve \(X = A\cos kx + B\sin kx\) with \(X(0)=0 \Rightarrow A=0\), and \(\sin kL=0 \Rightarrow k = n\pi/L\).
3. Solve \(T_n = C_n\cos\omega t + D_n\sin\omega t\) with \(\omega = n\pi c/L\).
4. Superpose: \(u = \sum_{n=1}^\infty \sin\frac{n\pi x}{L}\left(C_n\cos\omega_n t + D_n\sin\omega_n t\right)\).
5. Fit initial conditions using Fourier sine coefficients:
   \[ C_n = \frac{2}{L}\int_0^L f(x)\sin\frac{n\pi x}{L}dx,\qquad D_n = \frac{2}{n\pi c}\int_0^L g(x)\sin\frac{n\pi x}{L}dx. \]

Example: if the string is released from rest with initial shape \(f(x)=x(L-x)\), then \(D_n=0\) and \(C_n\) is obtained from the sine-series expansion of a parabola.

**Exam tip:** Write the boundary conditions before separating variables, and state the final series with its coefficients explicitly; most marks are for the coefficients.

## Quick self-check

1. **What physical quantity is \(c\) in the wave equation?** The wave propagation speed, \(\sqrt{T/\rho}\) for a string.
2. **Which boundary conditions give sine modes for a string?** Fixed ends \(u(0,t)=u(L,t)=0\).
3. **How is the initial velocity condition handled?** By differentiating the series in \(t\) and expanding \(g(x)\) as a Fourier sine series to determine \(D_n\).
