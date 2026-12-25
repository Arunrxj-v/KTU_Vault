# MECHANICS OF SOLIDS (MET201) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies stresses and deflections in beams. It derives the flexure formula for pure bending, defines section modulus and flexural rigidity, and applies them to rectangular sections. It then covers beam deflection using the moment-curvature relation, double integration and Macaulay's method.

## Stresses in Beams - Pure Bending
Pure bending means a constant bending moment with zero shear force.
- Assumptions: plane sections remain plane, the material is homogeneous and elastic, E is the same in tension and compression, and deflections are small compared with the radius of curvature.
- Derivation: strain \(\varepsilon=y/R\), stress \(\sigma=Ey/R\), and equilibrium \(M=\int\sigma y\,dA=\frac{EI}{R}\), giving \(\frac{M}{I}=\frac{\sigma}{y}=\frac{E}{R}\).

## Flexure Formula and Section Modulus
- \(\sigma=\frac{My}{I}\), maximum at the extreme fibre: \(\sigma_{max}=\frac{M}{Z}\).
- Section modulus \(Z=I/y_{max}\).
- Flexural rigidity is \(EI\) - the beam's resistance to bending.
For a rectangular section \(b\times d\): \(I=\frac{bd^3}{12}\), \(Z=\frac{bd^2}{6}\), \(\sigma_{max}=\frac{6M}{bd^2}\). The neutral axis passes through the centroid of a homogeneous cross-section.
Limitations: the formula is valid in the elastic range, for homogeneous materials, and away from stress concentrations such as load points and supports.
**Exam tip:** For a T-section or I-section the neutral axis passes through the centroid, so find ȳ first, then I about that axis.

## Deflection of Beams
- Moment-curvature relation: \(\frac{1}{R}=\frac{M}{EI}\), or \(\frac{d^2y}{dx^2}=\frac{M}{EI}\) with the usual sign convention.
- Assumptions: elastic material, small deflections (slope squared negligible), plane sections remain plane.

## Double Integration Method
Integrate \(EI\frac{d^2y}{dx^2}=M(x)\) twice:
\(EI\frac{dy}{dx}=\int M\,dx+C_1\), \(EIy=\iint M\,dx\,dx+C_1x+C_2\).
Apply boundary conditions: \(y=0\) at simple supports; \(y=0\) and \(dy/dx=0\) at a fixed end. For a cantilever with point load P at the free end, \(y_{max}=\frac{PL^3}{3EI}\) at the free end; for a simply supported beam with central load, \(y_{max}=\frac{PL^3}{48EI}\); with UDL, \(y_{max}=\frac{5wL^4}{384EI}\) at mid-span.

## Macaulay's Method
Write one bending moment equation for the whole beam using bracket terms \(\langle x-a\rangle^n\) that are ignored for \(x<a\). Integrate once for slope and twice for deflection, leaving only two constants to determine. This handles several loads and overhanging beams efficiently, since the brackets are integrated without expanding and one equation stays valid over the whole span.

## Quick self-check
1. State the flexure formula.
   *\(M/I=\sigma/y=E/R\).*
2. What is the section modulus of a rectangular section?
   *\(bd^2/6\).*
3. What boundary conditions are used at a fixed end?
   *Deflection and slope are both zero.*
