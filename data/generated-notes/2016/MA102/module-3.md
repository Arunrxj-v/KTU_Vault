# Differential Equations (MA102) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module develops Fourier series: representing periodic functions as sums of sines and cosines. It covers periodic functions, the orthogonality of sine and cosine functions, Euler's formulas, even and odd function series, and half-range expansions. These representations are used later for solving wave and heat equations.

## Periodic functions

A function \(f(x)\) is periodic with period \(p\) if \(f(x+p)=f(x)\) for all \(x\); the smallest such positive \(p\) is the fundamental period.

- A Fourier series needs the period \(2\pi\) or \(2L\) matching the function.
- If \(f\) has period \(2L\), substitute \(x = \frac{L}{\pi}t\) to reduce to period \(2\pi\).
- A piecewise-smooth periodic function may have jump discontinuities; its series converges to the average of the one-sided limits there.

## Orthogonality of sine and cosine functions

Over \([-\pi, \pi]\):

\[ \int_{-\pi}^{\pi} \sin nx \sin mx\,dx = \int_{-\pi}^{\pi} \cos nx \cos mx\,dx = \pi\delta_{nm}, \qquad \int_{-\pi}^{\pi} \sin nx \cos mx\,dx = 0. \]

- This orthogonality is what lets us isolate each coefficient.
- The statement is used without proof in this course.
- Constants \(1\), \(\cos nx\), \(\sin nx\) form an orthogonal system.

## Fourier series and Euler's formulas

For a \(2\pi\)-periodic function \(f(x)\),

\[ f(x)\sim \frac{a_0}{2} + \sum_{n=1}^{\infty}\big(a_n\cos nx + b_n\sin nx\big), \]

with

\[ a_0 = \frac{1}{\pi}\int_{-\pi}^{\pi} f(x)\,dx,\quad a_n = \frac{1}{\pi}\int_{-\pi}^{\pi} f(x)\cos nx\,dx,\quad b_n = \frac{1}{\pi}\int_{-\pi}^{\pi} f(x)\sin nx\,dx. \]

- For period \(2L\), replace \(\pi\) by \(L\) and \(nx\) by \(n\pi x/L\).
- Convergence at points of discontinuity is to \(\frac{f(x^+)+f(x^-)}{2}\).
- Integrals can often be simplified using symmetry before computing.

**Exam tip:** Compute \(a_0, a_n, b_n\) carefully; most errors come from integration by parts, not from the formula.

## Fourier cosine series and Fourier sine series (even and odd functions)

- If \(f\) is **even**, \(f(-x)=f(x)\): all \(b_n=0\), and the series contains only cosine terms with \(a_n = \frac{2}{\pi}\int_0^{\pi} f(x)\cos nx\,dx\).
- If \(f\) is **odd**, \(f(-x)=-f(x)\): all \(a_n=0\), and the series contains only sine terms with \(b_n = \frac{2}{\pi}\int_0^{\pi} f(x)\sin nx\,dx\).
- Products follow the usual parity rules: even × odd = odd, so integrals over symmetric intervals vanish.

## Half-range expansions

On a half range \((0, L)\) a function can be expanded in either cosines or sines by extending it appropriately:

- **Cosine half-range:** extend as an even function; \(f(x) = \frac{a_0}{2} + \sum a_n\cos\frac{n\pi x}{L}\).
- **Sine half-range:** extend as an odd function; \(f(x) = \sum b_n\sin\frac{n\pi x}{L}\).
- Both expansions converge to \(f(x)\) on \((0,L)\), but to different periodic extensions outside.

**Exam tip:** State the extension (even or odd) you choose before writing the coefficients; the examiner looks for that justification. Known results such as \(\sum 1/n^2 = \pi^2/6\) often follow by evaluating the series at a point.

## Quick self-check

1. **What symmetry eliminates the sine coefficients?** An even function.
2. **What does a Fourier series converge to at a jump discontinuity?** The average of the left- and right-hand limits.
3. **Why are half-range expansions useful?** They represent a function defined only on \((0,L)\) as either a cosine or a sine series, as needed by boundary conditions.
