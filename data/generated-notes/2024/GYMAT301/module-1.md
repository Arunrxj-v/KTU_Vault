# Mathematics for Physical Science (GYMAT301) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the Fourier integral representation of a function and the Fourier cosine, sine and exponential transforms, together with their linearity and derivative rules - the working tools for boundary value and initial value problems.

## From Fourier series to the Fourier integral
A Fourier series represents a periodic function on [-L, L]:
f(x) = a₀/2 + Σ_{n=1}^∞ [a_n cos(nπx/L) + b_n sin(nπx/L)].
Letting L → ∞ passes from the periodic expansion to the Fourier integral:
f(x) = (1/π) ∫₀^∞ [A(ω) cos ωx + B(ω) sin ωx] dω,
with A(ω) = ∫_{-∞}^{∞} f(t) cos ωt dt and B(ω) = ∫_{-∞}^{∞} f(t) sin ωt dt. Dirichlet conditions ensure convergence at continuity points; at a jump the integral gives the mean of the one-sided limits.

## Fourier cosine and sine integrals
- For even f: f(x) = (2/π) ∫₀^∞ A(ω) cos ωx dω with A(ω) = ∫₀^∞ f(t) cos ωt dt.
- For odd f: f(x) = (2/π) ∫₀^∞ B(ω) sin ωx dω with B(ω) = ∫₀^∞ f(t) sin ωt dt.
- They apply when f is given on [0, ∞) and extended evenly or oddly - natural for insulated or fixed ends.

## Fourier cosine and sine transforms
With the symmetric convention:
F_c(ω) = √(2/π) ∫₀^∞ f(x) cos ωx dx, inverse f(x) = √(2/π) ∫₀^∞ F_c(ω) cos ωx dω.
F_s(ω) = √(2/π) ∫₀^∞ f(x) sin ωx dx, inverse f(x) = √(2/π) ∫₀^∞ F_s(ω) sin ωx dω.
- **Example:** F_c{e^{-ax}} = √(2/π) a/(a² + ω²) and F_s{e^{-ax}} = √(2/π) ω/(a² + ω²) for a > 0.
- The cosine transform suits Neumann (insulated) boundary conditions; the sine transform suits Dirichlet (zero) boundary conditions.

## Fourier transform and its inverse
F(ω) = F{f}(ω) = ∫_{-∞}^{∞} f(x) e^{-iωx} dx, with inverse f(x) = (1/2π) ∫_{-∞}^{∞} F(ω) e^{iωx} dω.
- An alternative convention is F(ω) = (1/√(2π))∫ f(x)e^{-iωx}dx - state which convention you use.
- Relationship: for even f the transform is related to the cosine transform, and for odd f to the sine transform.
- **Example:** F{e^{-a|x|}} = 2a/(a² + ω²) for a > 0.
- **Exam tip:** Keep one convention throughout a problem; mixing the placement of 1/2π is a common error.

## Linearity and transforms of derivatives
- Linearity: F{af + bg} = aF{f} + bF{g}, and similarly for the cosine and sine transforms.
- For the exponential transform (assuming f vanishes at ±∞):
F{f′} = iω F(ω), and F{f″} = -ω² F(ω).
- Cosine transform: F_c{f″} = -ω² F_c(ω) - f′(0).
- Sine transform: F_s{f″} = -ω² F_s(ω) + ω f(0).
- These rules turn differential equations into algebraic ones: e.g. the heat equation u_t = α² u_xx on the half-line becomes an ODE in t after a sine transform.

## Quick self-check
1. Which transform suits f given on [0, ∞) with u(0) = 0? - The Fourier sine transform.
2. What is F{f″} in terms of F(ω)? - -ω²F(ω), assuming f and f′ vanish at infinity.
3. Why is the Fourier integral the limit of Fourier series? - The period 2L tends to infinity, so the discrete harmonics merge into a continuum of frequencies.
