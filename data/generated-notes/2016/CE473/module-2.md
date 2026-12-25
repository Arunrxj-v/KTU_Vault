# Advanced Computational Techniques and Optimization (CE473) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Interpolation estimates unknown values between data points, curve fitting finds the best functional relationship for scattered data, and numerical integration evaluates definite integrals from tabulated values. These are the core tools for processing engineering measurements.

## Lagrange interpolation
For n + 1 data points, the interpolating polynomial is:
**P(x) = Σ yi Li(x)** where **Li(x) = Π (x - xj)/(xi - xj)** for j ≠ i.

Example: given f(1) = 2, f(2) = 4, f(3) = 8, f(7) = 128, find f(5). Set up the four Lagrange basis polynomials and evaluate at x = 5 (answer: 32, since the data follow f(x) = 2^x).

**Past KTU question:** Apply Lagrange's formula to find f(5), given f(1) = 2, f(2) = 4, f(3) = 8, f(7) = 128.
**Past KTU question:** From the given data, calculate cos 1.15 using Lagrange's interpolation formula.

Key point: the polynomial passes exactly through all data points, but high-degree interpolation may oscillate (Runge's phenomenon).

## Spline interpolation
A spline is a piecewise polynomial with continuity conditions at knots; a cubic spline matches value, slope and curvature.

Advantages over linear interpolation:
- Smooth derivatives, so it is suitable for gradients and optimisation.
- Less oscillation than high-degree polynomials.
- Good accuracy with many data points.

**Past KTU question:** What are the advantages of spline interpolation over linear interpolation?

## Curve fitting by least squares
To fit y = a x^b (or p V^γ = k), take logarithms: log y = log a + b log x, then apply linear least squares:
**b = [n Σ(uv) - Σu Σv] / [n Σu² - (Σu)²]**, with u = log x, v = log y.

Example: pressure-volume data following pV^γ = k: plot log p against log V; the slope is -γ and the intercept is log k.

**Past KTU question:** The pressure and volume of a gas are related by pV^γ = k. Fit this equation to the given observations.

Key point: linearising the model turns a nonlinear fitting problem into two normal equations.

## Numerical integration
- **Trapezoidal rule:** ∫ f dx ≈ h/2 [f0 + 2(f1 + ... + fn-1) + fn].
- **Simpson's 1/3 rule:** ∫ f dx ≈ h/3 [f0 + 4(f1 + f3 + ...) + 2(f2 + f4 + ...) + fn] for an even number of intervals.
- **Simpson's 3/8 rule:** ∫ f dx ≈ 3h/8 [f0 + 3f1 + 3f2 + 2f3 + ... + fn] for a multiple of three intervals.

Example: evaluate ∫ from 0 to 1 of e^x dx with h = 0.25 using Simpson's 1/3 rule; compare with the exact value e - 1 = 1.7183.

**Past KTU question:** Evaluate the integral using (i) Simpson's 1/3 rule and (ii) Simpson's 3/8 rule.
**Past KTU question:** Estimate the area under the curve using Simpson's rule.

Key point: Simpson's rules are exact for polynomials up to degree 3 (1/3 rule: degree 2; 3/8 rule: degree 3), so they beat the trapezoidal rule on smooth functions.

## Newton-Cotes quadrature
Closed Newton-Cotes formulas use endpoints; open formulas use only interior points. The general form is:
**∫ f dx ≈ h Σ wi fi**
with weights derived from integrating the Lagrange interpolating polynomial. The error term for Simpson's 1/3 rule is -(b-a)h⁴ f⁽⁴⁾(ξ)/180.

**Past KTU question:** Derive Newton-Cotes open quadrature formula for numerical integration.

## Quick self-check
1. State the Simpson's 1/3 rule formula.
   - h/3 [f0 + 4(odd ordinates) + 2(even ordinates) + fn] with an even number of intervals.
2. How do you fit y = ax^b?
   - Take logs, fit a straight line by least squares to log y vs log x, then exponentiate.
3. Why can high-degree interpolation be unstable?
   - Runge's phenomenon: oscillations near the ends of the interval for many equally spaced points.
