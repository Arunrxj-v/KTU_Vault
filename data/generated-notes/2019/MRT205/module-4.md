# MECHANICS OF SOLIDS (MRT205) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the flexure and shear stress formulas for beams, beam deflection by double integration, and the classical theories of failure. It derives the bending and shear equations, discusses economic sections, and compares Rankine, Guest, Saint-Venant, Hencky-von Mises and Haigh criteria.

## Flexural Formula
Derivation under the usual assumptions (plane sections, elastic homogeneous material, small deflections): \(\varepsilon=y/R\), \(\sigma=Ey/R\), \(M=\frac{EI}{R}\), hence:
\(\frac{M}{I}=\frac{\sigma}{y}=\frac{E}{R}\)
- Section modulus \(Z=I/y_{max}\); flexural rigidity \(EI\).
- Bending stress problems: for a rectangular section \(\sigma_{max}=\frac{6M}{bd^2}\); for a circular section \(I=\frac{\pi d^4}{64}\) and \(Z=\frac{\pi d^3}{32}\); for an I-section find the centroid, then I about it.
- Economic sections: a section is efficient when most of its area lies far from the neutral axis, giving a high \(I/c\) per unit weight - I-sections and hollow sections beat solid rectangles.

## Shear Stress Formula for Beams
Derivation from horizontal equilibrium of a slice: the difference in bending force \(\frac{dM}{I}\int y\,dA\) is balanced by shear on the plane, giving \(\tau=\frac{VQ}{Ib}\), where \(Q=\int_{area} y\,dA\) above the level. For a rectangular section:
\(\tau(y)=\frac{V}{2I}\left(\frac{d^2}{4}-y^2\right)\), parabolic, zero at top and bottom, \(\tau_{max}=1.5\frac{V}{A}\) at the neutral axis. In an I-section the web carries most of the shear, which is why thin webs are efficient.

## Deflection of Beams - Double Integration
\(EI\frac{d^2y}{dx^2}=M(x)\). Integrate twice and apply support conditions. Examples: cantilever with end load P, \(y_{max}=\frac{PL^3}{3EI}\); simply supported with central load, \(y_{max}=\frac{PL^3}{48EI}\); simply supported with UDL, \(y_{max}=\frac{5wL^4}{384EI}\).

## Theories of Failure
Used to compare a complex stress state with a simple tension test:
- Rankine (maximum normal stress): failure when \(\sigma_1=\sigma_y\) - suitable for brittle materials.
- Guest (maximum shear stress, Tresca): \(\tau_{max}=\frac{\sigma_1-\sigma_3}{2}=\frac{\sigma_y}{2}\) - ductile materials, conservative.
- Saint-Venant (maximum normal strain): \(\varepsilon_1=\sigma_y/E\).
- Hencky-von Mises (maximum distortion energy): \(\sqrt{\sigma_1^2+\sigma_2^2+\sigma_3^2-\sigma_1\sigma_2-\sigma_2\sigma_3-\sigma_3\sigma_1}=\sigma_y\) - best for ductile metals.
- Haigh (maximum strain energy): \(\sigma_1^2+\sigma_2^2+\sigma_3^2=\sigma_y^2\) - conservative and less accurate for ductile materials.
**Exam tip:** Brittle materials → Rankine; ductile materials → von Mises (or Tresca when conservative). Graceful failure of a ductile part is preceded by yielding, which is why the von Mises criterion correlates best with test data.

## Quick self-check
1. State the flexure formula.
   *\(M/I=\sigma/y=E/R\).*
2. What is the maximum shear stress in a rectangular section?
   *\(1.5V/A\) at the neutral axis.*
3. Which failure theory suits ductile materials best?
   *Maximum distortion energy (von Mises).*
