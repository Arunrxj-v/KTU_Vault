# MECHANICS OF SOLIDS (MRT205) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers torsion of circular shafts, shear force and bending moment diagrams for beams, and the normal and shear stresses those beams carry. It derives the torsion formula and develops beam design and the basic stress equations.

## Torsional Deformation of Circular Shafts
- Assumptions: plane sections remain plane, circular sections remain circular, the material is elastic and homogeneous, and shear stress varies linearly with radius.
- Derivation: shear strain \(\gamma=r\theta/L\), so \(\tau=Gr\theta/L\). Torque is \(T=\int\tau r\,dA=\frac{G\theta}{L}J\), giving:
\(\frac{T}{J}=\frac{\tau}{r}=\frac{G\theta}{L}\)
- Torsional rigidity: \(GJ\); polar moment: \(J=\frac{\pi d^4}{32}\) (solid) or \(\frac{\pi(D^4-d^4)}{32}\) (hollow). The shear strain varies linearly from zero at the axis to maximum at the surface.
- Design of transmission shafts: power \(P=T\omega\) with \(\omega=2\pi N/60\), so \(T=\frac{60P}{2\pi N}\); then \(d\ge\sqrt[3]{16T/(\pi\tau_{allow})}\) for a solid shaft (for a hollow shaft divide by \((1-k^4)\) inside the cube root, with \(k=d_i/d_o\)).
- Solid versus hollow: for equal weight a hollow shaft has a larger J and carries more torque; for the same torque it is lighter.
**Exam tip:** Keep T in N·m, P in watts and N in rpm when using \(T=60P/(2\pi N)\).

## Shear Force and Bending Moment Diagrams
For cantilever and simply supported beams: \(\frac{dV}{dx}=-w\), \(\frac{dM}{dx}=V\). Draw the SFD from the loads, then the BMD from the area of the SFD. Key values: a cantilever with a point load at the free end gives \(M=-PL\) at the fixed end; a simply supported beam with UDL gives \(M_{max}=wL^2/8\) at mid-span; with a central point load \(M_{max}=PL/4\).

## Normal and Shear Stress in Beams
- Normal (bending) stress: \(\sigma=\frac{My}{I}\), with \(\sigma_{max}=\frac{M}{Z}\) and \(Z=I/y_{max}\).
- Shear stress at a level: \(\tau=\frac{VQ}{Ib}\), where Q is the first moment of the area beyond that level about the neutral axis.
For a rectangular section this gives a parabolic distribution with \(\tau_{max}=\frac{3V}{2A}\) at the neutral axis. The maximum bending stress occurs at the extreme fibre, while the maximum shear stress occurs at the neutral axis - the two are not at the same location.

## Quick self-check
1. What is the maximum shear stress in a solid circular shaft?
   *\(\tau_{max}=16T/(\pi d^3)\).*
2. Where is the maximum bending moment in a simply supported beam under UDL?
   *At mid-span, \(wL^2/8\).*
3. Where is the maximum shear stress in a rectangular beam section?
   *At the neutral axis, \(1.5V/A\).*
