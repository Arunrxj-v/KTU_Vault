# MECHANICS OF SOLIDS (MET201) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers compound stresses and column stability. It develops stresses on inclined planes for uniaxial and biaxial loading, with and without shear, finds principal planes and stresses, and presents Mohr's circle graphically. It then analyses the buckling of long columns with Euler's formula for different end conditions and Rankine's formula for intermediate columns.

## Stress on an Inclined Plane - Uniaxial Stress
For a bar under axial stress σ on a plane inclined at θ to the cross-section:
- Normal stress: \(\sigma_n=\sigma\cos^2\theta=\frac{\sigma}{2}(1+\cos2\theta)\).
- Shear stress: \(\tau=\frac{\sigma}{2}\sin2\theta\).
- Maximum shear is \(\sigma/2\) at 45°; maximum normal stress is σ at θ=0.

## Biaxial Stress and Combined Normal and Shear Stress
For biaxial stresses σx and σy on a plane at θ:
\(\sigma_n=\sigma_x\cos^2\theta+\sigma_y\sin^2\theta\), \(\tau=\frac{\sigma_x-\sigma_y}{2}\sin2\theta\).
With shear τxy as well:
\(\sigma_n=\frac{\sigma_x+\sigma_y}{2}+\frac{\sigma_x-\sigma_y}{2}\cos2\theta+\tau_{xy}\sin2\theta\)
\(\tau=-\frac{\sigma_x-\sigma_y}{2}\sin2\theta+\tau_{xy}\cos2\theta\).

## Principal Planes and Principal Stresses
Principal planes carry no shear; their orientation is \(\tan2\theta_p=\frac{2\tau_{xy}}{\sigma_x-\sigma_y}\).
The principal stresses are:
\(\sigma_{1,2}=\frac{\sigma_x+\sigma_y}{2}\pm\sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2+\tau_{xy}^2}\)
and the maximum shear stress is \(\tau_{max}=\frac{\sigma_1-\sigma_2}{2}\).
**Exam tip:** Principal stresses are the eigenvalues of the 2-D stress tensor - check that \(\sigma_1+\sigma_2=\sigma_x+\sigma_y\).

## Mohr's Circle of Stress
Plot normal stress σ on the horizontal axis and shear τ on the vertical axis. The centre is at \(\left(\frac{\sigma_x+\sigma_y}{2},0\right)\) and the radius is \(\sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2+\tau_{xy}^2}\). The circle's extremes give the principal stresses and the top and bottom give the maximum shear. A plane rotated by θ maps to a point rotated by 2θ on the circle.

## Buckling and Stability of Long Columns
Columns fail by buckling (lateral deflection) rather than crushing when they are slender.
- Euler's buckling load: \(P_{cr}=\frac{\pi^2EI}{L_e^2}\), where \(L_e=KL\) is the effective length.
- End conditions: both ends hinged K=1; fixed-free K=2; fixed-fixed K=0.5; fixed-hinged K=0.707.
- Derivation for both ends hinged: \(EI\frac{d^2y}{dx^2}+Py=0\), giving \(y=A\sin(kx)+B\cos(kx)\) with \(k^2=P/EI\); boundary conditions \(y(0)=y(L)=0\) give \(\sin kL=0\), so \(kL=n\pi\) and \(P_{cr}=\frac{\pi^2EI}{L^2}\) for n=1.
- Rankine's formula for intermediate columns: \(P_R=\frac{\sigma_c A}{1+a(L_e/k)^2}\), where \(\sigma_c\) is the crushing stress, k the least radius of gyration, and \(a=\sigma_c/(\pi^2E)\). It is used where Euler's formula overestimates strength.

## Quick self-check
1. What is the maximum shear stress in a bar under uniaxial tension σ?
   *σ/2 at 45°.*
2. Give Euler's buckling load for a column with both ends fixed.
   *\(P_{cr}=\pi^2EI/(0.5L)^2=4\pi^2EI/L^2\).*
3. What does the radius of Mohr's circle equal?
   *The maximum shear stress.*
