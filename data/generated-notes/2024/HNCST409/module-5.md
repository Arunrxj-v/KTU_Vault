# Advanced Mathematics For Computer Science (HNCST409) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers how computers approximate continuous mathematics: floating-point arithmetic, interpolation, quadrature and integral transforms. Understanding the error of each method matters as much as the method itself.

## Floating-Point Arithmetic and Error Analysis
Floating-point numbers store a sign, exponent and mantissa, giving relative precision of about 2^-53, roughly 1.1 x 10^-16, in double precision.
- Absolute error is |x - x_hat|; relative error is |x - x_hat| / |x|.
- Rounding errors accumulate slowly in stable algorithms but explosively in unstable ones.
- Catastrophic cancellation occurs when nearly equal numbers are subtracted; rearrange algebraically to avoid it.
- A problem's condition number measures error amplification; an algorithm is stable if it does not amplify beyond that.
**Exam tip:** For quadratic roots use the stable form and compute the other root from the product c/a.

## Interpolation and Curve Fitting
Interpolation passes exactly through data; fitting approximates noisy data.
- Lagrange interpolation L(x) = sum y_j l_j(x) with l_j(x) = product over k not j of (x - x_k) / (x_j - x_k).
- Newton divided differences allow efficient incremental update when a point is added.
- Exactly n + 1 distinct points determine a unique polynomial of degree at most n.
- Least squares minimises the sum of squared residuals; the normal equations give the line parameters.
- High-degree interpolation can oscillate (Runge phenomenon); splines or lower degree are usually better.
**Exam tip:** State the uniqueness condition (distinct nodes) before quoting the interpolating polynomial.

## Numerical Integration and Differentiation
Quadrature approximates definite integrals by weighted samples.
- Trapezoidal rule: (h/2)[f0 + 2(f1 + ... + f_{n-1}) + fn], with error O(h^2).
- Simpson's 1/3 rule: (h/3)[f0 + 4 f1 + 2 f2 + 4 f3 + ... + fn], requires an even number of intervals and has error O(h^4).
- Richardson extrapolation combines two estimates to raise the order of accuracy.
- Derivatives use finite differences such as (f(x+h) - f(x-h)) / (2h), with an optimal h balancing truncation and rounding.
**Exam tip:** Check the parity of the interval count before applying Simpson's rule.

## Fourier, Laplace and z-Transforms
Transforms convert convolution and differential equations into multiplication.
- The DFT X_k = sum x_n e^{-j 2 pi k n / N} samples the spectrum and the FFT computes it in O(N log N).
- The Laplace transform converts ODEs into algebra in s; the region of convergence determines stability for causal systems.
- The z-transform plays the same role for discrete-time systems; poles inside the unit circle mean stability.
- Convolution in time maps to multiplication in the transform domain.
**Exam tip:** Remember the DFT is periodic with period N and that Parseval's theorem links time and frequency energy.

## Quick self-check
1. **Why is direct evaluation of roots of a quadratic sometimes inaccurate?** Subtracting nearly equal numbers causes catastrophic cancellation.
2. **How many points determine a degree-n polynomial?** n + 1 points with distinct abscissae.
3. **What parity does Simpson's rule require?** An even number of intervals.
