# MECHANICS OF SOLIDS (MET201) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers torsion of circular shafts and beam analysis. It develops the torsion formula and its assumptions, then sets out beam classification, support conditions, the differential relations between load, shear force and bending moment, and the drawing of shear force and bending moment diagrams for cantilever and simply supported beams under point loads and UDLs.

## Torsion of Circular Shafts
- Assumptions: circular sections remain circular, plane sections remain plane (no warping), the material is elastic and homogeneous, and shear stress is proportional to radius.
- Torsion equation: \(\frac{T}{J}=\frac{\tau}{r}=\frac{G\theta}{L}\).
- Maximum shear stress: \(\tau_{max}=\frac{Tr_{max}}{J}\), i.e. \(\tau_{max}=\frac{16T}{\pi d^3}\) for a solid shaft.
- Polar modulus: \(Z_p=J/r_{max}\).
- Torsional rigidity: \(GJ\) - the torque needed for unit twist.
- Shaft design: choose d so that \(\tau_{max}\le\tau_{allowable}\); \(d=\sqrt[3]{\frac{16T}{\pi\tau_{allow}}}\) for a solid shaft. The angle of twist is \(\theta=\frac{32TL}{\pi d^4G}\), and the power transmitted is \(P=T\omega\).
**Exam tip:** For a hollow shaft \(J=\frac{\pi}{32}(D^4-d^4)\); for the same weight a hollow shaft is more efficient than a solid one.

## Beams - Classification and Supports
- Types: cantilever (fixed at one end, free at the other), simply supported, overhanging, fixed-fixed and continuous.
- Supports: roller (one vertical reaction), hinge/pin (two reactions), fixed (three reactions).
- Loads: point load, uniformly distributed load (UDL), uniformly varying load (UVL), applied moment.

## Differential Relations Between Load, Shear Force and Bending Moment
\(\frac{dV}{dx}=-w\), \(\frac{dM}{dx}=V\), \(\frac{d^2M}{dx^2}=-w\). Consequences: the area under the load diagram equals the change in shear; the area under the shear diagram equals the change in bending moment; where shear is zero the bending moment is maximum.

## SFD and BMD for Cantilever and Simply Supported Beams
- Cantilever with point load P at the free end: shear is -P throughout, \(M_x=-PL\) at the fixed end (hogging).
- Simply supported beam with central point load: reactions \(P/2\), \(M_{max}=\frac{PL}{4}\).
- Simply supported beam with UDL w: reactions \(wL/2\), shear linear, \(M_{max}=\frac{wL^2}{8}\).
- Cantilever with UDL: \(M_{max}=-\frac{wL^2}{2}\) at the fixed end.
The point of inflection is where the bending moment changes sign (curvature reverses), typically under a change of loading or in overhanging beams.

## Quick self-check
1. State the torsion equation.
   *\(T/J=\tau/r=G\theta/L\).*
2. Where does the maximum bending moment occur in a beam?
   *Where the shear force is zero.*
3. What is the maximum BM in a simply supported beam with UDL?
   *\(wL^2/8\) at mid-span.*
