# Vectorcalculus , Differential Equations And Transforms (MAT102) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers Fourier analysis for non-periodic functions: the Fourier integral representation, the Fourier transform and its sine and cosine variants, the convolution theorem and Parseval's identity. These tools convert functions on the whole real line into frequency-domain representations, complementing the Laplace transform.

## Fourier Integral Representation
A (piecewise smooth, absolutely integrable) non-periodic function can be written as
**f(x) = (1/π) ∫₀^∞ [A(w) cos wx + B(w) sin wx] dw**,
with A(w) = ∫_{−∞}^{∞} f(v) cos wv dv and B(w) = ∫_{−∞}^{∞} f(v) sin wv dv.
It is the Fourier series in the limit as the period tends to infinity. Example: for f(x) = e^{−kx} (x > 0, k > 0), the cosine integral representation gives
∫₀^∞ cos wx/(k² + w²) dw = (π/2k) e^{−kx}.

## Fourier Transform
**F{f(x)} = f̂(w) = (1/√(2π)) ∫_{−∞}^{∞} f(x) e^{−iwx} dx** (a common convention; some texts omit the factor or use 2π differently).
- Inverse: f(x) = (1/√(2π)) ∫ f̂(w) e^{iwx} dw.
- Properties: linearity; derivative rule F{f′} = iw f̂(w); scaling; shifting in x gives a phase factor e^{−iaw}.
- Example: F{e^{−x²}} = (1/√2) e^{−w²/4}; then F{x e^{−x²}} = i d/dw[(1/√2)e^{−w²/4}] = −i w/(2√2) e^{−w²/4} (using F{x f} = i (d/dw) f̂).

## Fourier Sine and Cosine Transforms
For f defined on (0, ∞):
- **Cosine transform:** F_c(w) = √(2/π) ∫₀^∞ f(x) cos wx dx, inverse f(x) = √(2/π) ∫₀^∞ F_c(w) cos wx dw.
- **Sine transform:** F_s(w) = √(2/π) ∫₀^∞ f(x) sin wx dx, inverse f(x) = √(2/π) ∫₀^∞ F_s(w) sin wx dw.
Example: F_c{e^{−ax}} = √(2/π) a/(a² + w²) for a > 0. The sine transform of x⁻¹ sin x exists: near 0 the integrand tends to w, and the tail converges by Dirichlet's test, since sin x sin wx/x is a product of a bounded factor and a term with bounded primitive ∫ sin x sin wx dx.

**Exam tip:** Use the cosine transform for even extensions and the sine transform for odd ones; use them when boundary conditions are given at x = 0.

## Convolution Theorem
With (f * g)(x) = ∫_{−∞}^{∞} f(u) g(x − u) du:
**F{f * g} = √(2π) F{f} F{g}** under the 1/√(2π) convention (or F{f}F{g} with the other convention - check your text's convention).
The theorem converts convolution into multiplication and underlies transfer-function analysis.

## Parseval's Identity
**∫_{−∞}^{∞} |f(x)|² dx = ∫_{−∞}^{∞} |f̂(w)|² dw** (with the matching convention), stating that Fourier transform preserves energy. It is used to evaluate integrals of squares of functions from known transforms.

## Quick self-check
1. *What is the Fourier transform of e^{−x²} (with the 1/√(2π) convention)?* - (1/√2) e^{−w²/4}.
2. *When is a sine transform preferred over a cosine transform?* - When the function or boundary conditions suggest an odd extension (e.g., f(0) = 0 conditions).
3. *What does Parseval's identity express?* - Conservation of energy between a function and its Fourier transform.
