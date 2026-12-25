# Vectorcalculus , Differential Equations And Transforms (MAT102) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the Laplace transform: its definition and existence, transforms of basic functions, shifting theorems, transforms of derivatives and integrals, solutions of differential equations, and the operational tools of unit step functions, Dirac delta, and the convolution theorem.

## Definition and Existence Theorem
For f(t) defined for t ≥ 0, **L{f(t)} = F(s) = ∫₀^∞ e^{−st} f(t) dt.** (Without proof) F exists for s > a if f is piecewise continuous on [0, ∞) and of exponential order |f(t)| ≤ M e^{at}. The transform is linear and unique for continuous f.

## Transforms of Basic Functions
- L{1} = 1/s, L{tⁿ} = n!/s^{n+1} (s > 0).
- L{e^{at}} = 1/(s − a).
- L{sin at} = a/(s² + a²), L{cos at} = s/(s² + a²).
- L{sinh at} = a/(s² − a²), L{cosh at} = s/(s² − a²).
- L{δ(t − a)} = e^{−as}.

## First Shifting Theorem
**L{e^{at} f(t)} = F(s − a).** Example: L{e^{−t} sinh 4t} = 4/((s + 1)² − 16) for s + 1 > 4.

## Transforms of Derivatives and Integrals
- L{f′} = sF(s) − f(0).
- L{f″} = s²F(s) − s f(0) − f′(0).
- L{f⁽ⁿ⁾} = sⁿF(s) − sⁿ⁻¹f(0) − … − f⁽ⁿ⁻¹⁾(0).
- L{∫₀ᵗ f(τ) dτ} = F(s)/s.
- Multiplication by t: L{t f(t)} = −F′(s); division: L{f(t)/t} = ∫_s^∞ F(u) du.

## Unit Step Function and Second Shifting Theorem
The unit step u(t − a) is 0 for t < a and 1 for t ≥ a. **L{f(t − a) u(t − a)} = e^{−as} F(s).** Equivalently, L{g(t) u(t − a)} = e^{−as} L{g(t + a)}. This handles piecewise-defined functions: rewrite them with u.

## Dirac Delta Function
δ(t − a) is zero except at a, with ∫ δ(t − a) dt = 1 over an interval containing a, and ∫₀^∞ f(t) δ(t − a) dt = f(a). Its Laplace transform is e^{−as}; it models an impulse, and solving with it produces a clear jump in the derivative.

## Solving Differential Equations
Take the Laplace transform of both sides, use the derivative formulas with initial conditions, solve algebraically for Y(s), and invert:
**y″ + 16y = 4δ(t − 3π), y(0) = 2, y′(0) = 0 ⇒ Y = 2s/(s² + 16) + 4e^{−3πs}/(s² + 16) ⇒ y = 2 cos 4t + sin(4(t − 3π)) u(t − 3π).**

## Inverse Transform and Convolution Theorem
Partial fractions and table entries give L⁻¹; shifting and the step function cover the rest. (Without proof) the **convolution theorem**:
**L{f * g} = F(s)G(s)**, where (f * g)(t) = ∫₀ᵗ f(τ) g(t − τ) dτ.
Hence L⁻¹{1/(s²(s² + ω²))} = (1/ω²)(t − sin ωt/ω) by convolving t with sin ωt/ω.

**Exam tip:** Rewrite piecewise functions with unit steps before transforming - it is the most reliable route.

## Quick self-check
1. *State the derivative formula for L{f″}.* - s²F(s) − s f(0) − f′(0).
2. *What is the first shifting theorem?* - Multiplying f by e^{at} shifts the transform: L{e^{at}f} = F(s − a).
3. *How does convolution help with inverse transforms?* - It turns a product F(s)G(s) into the convolution of the corresponding time functions.
