# Design Of Machine Elements-Ii (ME402) - Module 6
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
The connecting rod links piston and crankshaft, and pressure vessels contain fluids under pressure. This module covers connecting-rod design and the design of thin and thick cylindrical pressure vessels.

## Connecting rod
- Material: forged steel such as 40C8 or 45C8; aluminium alloys for high-speed engines.
- Shank: analysed as a column under compressive gas load and tensile inertia load; use Rankine–Gordon or Euler buckling with a factor of safety.
- Small end: piston-pin bearing, bush and pin loads; check bearing pressure and pin bending.
- Big end: bearing shells, cap, and connecting-rod bolts.
- Connecting-rod bolts: subjected to fatigue from inertia forces; preload improves fatigue life.
- Inertia bending stress: arises from the whipping motion of the rod at high speed; it increases with length and speed.
- Piston: carries gas load and inertia load; the pin and rings must be checked for bearing and wear.
**Exam tip:** Remember the connecting rod sees alternating gas compression and inertia tension, so buckling and fatigue both matter.

## Pressure vessels
- Thin cylinders (t/r < 10): hoop stress σh = pd/(2t); longitudinal stress σl = pd/(4t); maximum shear stress = pd/(4t).
- Thick cylinder equation (Lamé): σr = a − b/r² and σθ = a + b/r², with constants a and b from the boundary conditions.
  - At the inner radius: σθ = p(ro² + ri²)/(ro² − ri²), σr = −p.
  - At the outer radius: σθ = 2p ri²/(ro² − ri²), σr = 0.
- Open and closed cylinders: an open cylinder (such as a hydraulic cylinder) carries hoop stress only, while a closed cylinder also carries axial stress from the end pressure.
- Design checks usually use maximum principal stress for brittle vessels and maximum shear (or von Mises) for ductile ones.
**Exam tip:** For a closed thin cylinder, hoop stress is twice the longitudinal stress; use diameter d, not radius.

## Quick self-check
1. Give the hoop and longitudinal stresses in a thin cylinder. → σh = pd/(2t), σl = pd/(4t).
2. What distinguishes an open from a closed cylinder? → A closed cylinder carries axial stress from the end pressure; an open one does not.
3. Why is the connecting rod checked for buckling? → Because the gas load puts it in compression.
