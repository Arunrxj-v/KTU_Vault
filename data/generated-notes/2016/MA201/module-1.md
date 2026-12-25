# Linear Algebra and Complex Analysis (MA201) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module introduces the calculus of complex functions: limits, continuity and derivatives, analyticity, the Cauchy–Riemann equations and harmonic functions. The Cauchy–Riemann equations are the central test for analyticity and link complex analysis to Laplace's equation.

## Limit, continuity and derivative of complex functions

For \(f(z)\) defined near \(z_0\), \(\lim_{z\to z_0} f(z) = L\) means \(f(z)\) approaches \(L\) along every path.

- Continuity: \(\lim_{z\to z_0} f(z) = f(z_0)\).
- The derivative is \(f'(z_0)=\lim_{\Delta z\to 0}\frac{f(z_0+\Delta z)-f(z_0)}{\Delta z}\), if the limit is path-independent.
- \(f(z)=\bar z\) is continuous everywhere but differentiable nowhere.

**Exam tip:** To show a function is not differentiable at a point, take two paths (e.g. \(\Delta z\) real and imaginary) and show different limits.

## Analytic functions

A function is **analytic** at \(z_0\) if it is differentiable in some neighbourhood of \(z_0\); analytic in a domain if analytic at every point of the domain.

- Polynomials and \(e^z\), \(\sin z\), \(\cos z\) are entire (analytic on \(\mathbb{C}\)).
- Sums, products and quotients of analytic functions are analytic where defined.
- An analytic function cannot depend on \(\bar z\): \(f_{\bar z}=0\).

## Cauchy–Riemann equations

Write \(f(z)=u(x,y)+iv(x,y)\), \(z=x+iy\). If \(f\) is analytic then

\[ u_x = v_y, \qquad u_y = -v_x. \]

Conversely (sufficient condition), if \(u,v\) have continuous partial derivatives satisfying the C-R equations in a domain, then \(f\) is analytic there.

- Proof of the sufficient condition uses differentiability of \(u,v\) along \(x\) and \(y\) directions.
- The C-R equations in polar form are not required in this course, but are \(u_r = \frac{1}{r}v_\theta\), \(v_r = -\frac{1}{r}u_\theta\).
- \(f'(z) = u_x + i v_x = v_y - i u_y\).

Example: for \(f(z)=z^2\), \(u=x^2-y^2\), \(v=2xy\); \(u_x=2x=v_y\), \(u_y=-2y=-v_x\).

**Exam tip:** Testing the C-R equations is the standard first step for "is \(f\) analytic?"; state the partial derivatives explicitly.

## Laplace's equation

Differentiating the C-R equations gives

\[ u_{xx}+u_{yy}=0, \qquad v_{xx}+v_{yy}=0, \]

i.e. both real and imaginary parts of an analytic function are harmonic.

- This is why analytic functions solve many potential problems (electrostatics, ideal flow).
- \(u\) and \(v\) are conjugate harmonic functions.

## Harmonic functions and harmonic conjugate

A function \(u(x,y)\) is harmonic in a domain if \(u_{xx}+u_{yy}=0\) there. A harmonic conjugate \(v\) satisfies the C-R equations with \(u\), so \(u+iv\) is analytic.

- To find \(v\): use \(v_y = u_x\), integrate in \(y\), then determine the function of \(x\) from \(v_x = -u_y\).
- \(v\) exists in simply connected domains; in multiply connected domains it may be multi-valued.
- \(v\) is unique up to an additive constant.

Example: \(u=x^2-y^2\) gives \(v_y=2x\), so \(v=2xy+\phi(x)\); then \(v_x=2y+\phi'(x)=-u_y=2y\), so \(\phi'=0\) and \(v=2xy+C\).

**Exam tip:** Check your result by verifying the C-R equations at the end; it catches the constant-of-integration errors quickly.

## Quick self-check

1. **State the C-R equations.** \(u_x=v_y\) and \(u_y=-v_x\).
2. **Are C-R equations alone sufficient for analyticity?** Only with continuous partial derivatives (or differentiability) in the domain.
3. **How do you find a harmonic conjugate of \(u\)?** Integrate \(v_y=u_x\), then fix the remaining function of \(x\) using \(v_x=-u_y\).
