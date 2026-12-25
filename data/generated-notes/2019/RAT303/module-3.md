# SOLID MECHANICS (RAT303) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats torsional deformation of circular shafts and the analysis of beams - supports, loading, shear force and bending moment diagrams.

## Torsional deformation of circular shafts
Assumptions within the elastic range:
- Circular cross-sections remain circular and plane after twisting.
- The material is homogeneous, isotropic and elastic.
- The angle of twist varies linearly along the shaft, so shear strain varies linearly with radius.

Shear stress at radius ρ: \(\tau=T\rho/J\); maximum at the surface:

\[
\tau_{max}=\frac{TR}{J}
\]

Angle of twist:

\[
\theta=\frac{TL}{GJ}
\]

- **Polar moment of inertia:** solid shaft \(J=\pi d^4/32\); hollow shaft \(J=\pi(D^4-d^4)/32\).
- **Torsional rigidity:** GJ - the shaft's resistance to twist.

Basic design of a transmission shaft: for a solid shaft \(\tau_{max}=16T/(\pi d^3)\), so d is chosen for \(\tau_{max}\le\tau_{allow}\). For power P at speed N, \(T=P/(2\pi N)\) (SI), or \(T=60P/(2\pi n)\) for n in rpm.

**Exam tip:** Shafts in parallel share torque in proportion to their torsional stiffness: \(T_1/T_2=G_1J_1/(G_2J_2)\).

## Types of beams, loading and supports
A beam is a member loaded transversely.
- **Supports:** simply supported (pin + roller), cantilever (fixed), overhanging, continuous.
- **Loading:** point (concentrated) loads, uniformly distributed load (UDL), uniformly varying load (UVL), applied moments.

## Shear force and bending moment diagrams
Sign convention: upward shear on the left face is positive; sagging moment is positive.

Key relations: \(\frac{dV}{dx}=-w\), \(\frac{dM}{dx}=V\).

Procedure: find reactions from equilibrium, compute V and M by sections, and plot.

Standard cases:
- **Cantilever, end load P, length L:** \(V=-P\), \(M=-Px\); max \(|M|=PL\) at the fixed end.
- **Simply supported, central point load P:** reactions P/2; \(V=P/2\) then \(-P/2\); max \(M=PL/4\) at the centre.
- **Simply supported, UDL w over L:** reactions wL/2; \(V=w(L/2-x)\); \(M=wx(L-x)/2\); max \(M=wL^2/8\) at the centre.
- **Cantilever, UDL:** \(V=-wx\), \(M=-wx^2/2\); max \(|M|=wL^2/2\) at the support.

**Exam tip:** Draw the SFD and BMD together with values at every key point - marks are awarded for correct reactions and sign conventions.

## Quick self-check
1. τmax for a solid circular shaft? → \(16T/(\pi d^3)\).
2. Maximum bending moment in a simply supported beam with a central point load? → \(PL/4\).
3. Relation between shear force and bending moment? → \(V=dM/dx\).
