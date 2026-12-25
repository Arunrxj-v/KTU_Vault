# Mechanics of Solids (MR306) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module derives the flexural formula and examines bending and shear stress distributions in beams, including section modulus and economic sections. It then covers beam deflection by double integration and introduces the classical theories of failure.

## Flexural formula and section modulus
Bending of a beam produces normal stress `σ = My/I`, where `M` is the bending moment, `y` the distance from the neutral axis and `I` the second moment of area.
- Derivation uses plane sections remain plane, elastic material, and equilibrium of the moment with the stress distribution.
- Maximum stress at extreme fibre: `σmax = M/Z`, where `Z = I/ymax` is the section modulus.
- `EI` is the flexural rigidity, the beam's resistance to bending.
- For a rectangular section of width `b` and depth `d`: `I = bd³/12`, `Z = bd²/6`.
**Exam tip:** The ratio `I/y` rather than `I` alone decides the maximum bending stress; section modulus is the design quantity.

## Economic sections
An economic section places material far from the neutral axis so that a given `I` is achieved with minimum area.
- The ideal elastic section has most area near the extreme fibres (e.g., an I-section).
- A section is efficient when `Z/A` is large; compare candidates on this basis.
- Flanges of an I-beam carry most bending stress; the web mainly carries shear.
- For a given material and span, the lightest adequate section minimizes cost while meeting `σmax ≤ σallow`.
**Exam tip:** For a rectangular beam, bending stress falls with the square of the depth; orient the long side vertically.

## Shear stress formula for beams
The shear stress at a distance `y` from the neutral axis is `τ = VQ/(Ib)`.
- Derivation balances the difference of normal forces on a slice with the shear force at the cut.
- `Q` is the first moment of the area above (or below) the level about the neutral axis.
- For a rectangle: `τ = (V/(2I))((d/2)² - y²)`, parabolic, maximum `3V/(2A)` at the neutral axis and zero at the top and bottom.
- For an I-section, the web carries most of the shear and the flanges carry a smaller share.
**Exam tip:** Sketch the parabolic distribution and mark the neutral-axis maximum; numericals often ask for it directly.

## Deflection of beams by double integration
The elastic curve satisfies `EI d²y/dx² = M(x)` (with a sign convention).
- Integrate once for slope (`EI dy/dx = ∫M dx + C1`), twice for deflection (`EI y = ∫∫M dx² + C1x + C2`).
- Constants are found from boundary conditions: at a fixed support `y = 0` and slope `= 0`; at a simple support `y = 0`.
- Standard results: cantilever with end load `δmax = PL³/(3EI)`; simply supported beam with central load `δmax = WL³/(48EI)`.
- Use Macaulay brackets to handle multiple loads in one equation.
**Exam tip:** Write the moment equation for the last segment using Macaulay brackets; it avoids solving separate equations per segment.

## Theories of failure
Failure theories compare a complex stress state with a simple tensile test result.
- Rankine (maximum normal stress): failure when `σ1 = σy`.
- Guest (maximum shear stress, Tresca): failure when `σ1 - σ3 = σy`.
- Saint-Venant (maximum normal strain): failure when `σ1 - ν(σ2 + σ3) = σy`.
- Hencky–von Mises (maximum distortion energy): failure when `σ1² + σ2² + σ3² - σ1σ2 - σ2σ3 - σ3σ1 = σy²`.
- Haigh (maximum strain energy): failure when total strain energy per unit volume reaches that at yield in tension.
**Exam tip:** For ductile materials use von Mises or Tresca; for brittle materials use Rankine.

## Quick self-check
1. What is the section modulus of a rectangular section? Answer: `Z = bd²/6`.
2. What is the maximum shear stress in a rectangular beam? Answer: `3V/(2A)` at the neutral axis.
3. Which failure theory is preferred for ductile metals? Answer: Maximum distortion energy (von Mises), with Tresca as a conservative alternative.
