# Metallurgy And Materials Engineering (ME210) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the atomic and crystallographic foundation of materials engineering: how atoms bond, how they pack into crystals, how planes and directions are indexed, and how slip on those planes produces plastic deformation. It closes with Schmid's law, which links an applied stress to the shear stress actually resolved on a slip system.

## Atomic structure and bonding
**Definition:** the properties of a material begin with its electron configuration and the forces that hold atoms together.

- **Primary bonds** are strong: ionic (electrostatic attraction between ions, as in NaCl), covalent (shared electrons, as in diamond) and metallic (a "sea" of delocalised electrons).
- **Secondary bonds** are weak: hydrogen bonds and van der Waals forces. Hydrogen bonding explains why ice floats on water - the open hydrogen-bonded structure makes ice less dense than liquid water.
- Ionisation energy and electronegativity describe how easily electrons are lost or shared; differing electronegativity favours ionic bonding, while similar values favour covalent or metallic bonding.

**Exam tip:** relate bond type to properties - strong directional covalent bonds give hardness and brittleness, metallic bonds give ductility and electrical conductivity, weak secondary bonds give low melting points.

## Crystallography
**Definition:** a crystal is a solid whose atoms are arranged in a repeating periodic pattern described by a space lattice; the repeating unit is the unit cell.

- **BCC**: atoms at cube corners plus one at the body centre (e.g. alpha-iron). **FCC**: corners plus face centres (e.g. copper, aluminium). **HCP**: hexagonal stacking (e.g. magnesium, zinc).
- **Short-range order** means local atomic arrangement is ordered over a few atom distances (liquids, glasses); **long-range order** extends periodically over the whole crystal.
- Crystalline materials are anisotropic and have sharp melting points; amorphous materials are isotropic, lack a grain structure and soften gradually.

## Coordination number, radius ratio and density
The coordination number (CN) is the number of nearest neighbours: 8 for BCC, 12 for FCC and HCP.

- Atomic packing factor: BCC 0.68, FCC and HCP 0.74.
- Radius ratio rule: the stable CN depends on \(r_{cation}/r_{anion}\) - roughly 0.155-0.225 gives CN 3, 0.225-0.414 gives CN 4, 0.414-0.732 gives CN 6, and 0.732-1.0 gives CN 8.
- Theoretical density: \(\rho = nA/(V_c N_A)\), where \(n\) is atoms per unit cell, \(A\) atomic mass, \(V_c\) cell volume and \(N_A\) Avogadro's number.

**Polymorphism/allotropy** is the existence of a material in more than one crystal form - for example iron changes from BCC ferrite to FCC austenite on heating.

## Miller indices and slip systems
**Definition:** Miller indices \((hkl)\) label crystal planes and \([uvw]\) label directions, obtained by taking reciprocals of intercepts (planes) or resolving a direction vector onto the axes.

- Close-packed planes have high atomic density: \(\{111\}\) in FCC, \(\{110\}\) in BCC and \((0001)\) in HCP.
- FCC has 12 slip systems and is ductile; BCC has 48 possible systems but is more brittle at low temperature; HCP has few active systems and is the least ductile.
- Plastic deformation occurs by **slip** (dislocation motion on a slip plane) and **twinning** (mirror-image reorientation of the lattice).

## Schmid's law and critical resolved shear stress
**Schmid's law:** \(\tau = \sigma \cos\phi \cos\lambda\), where \(\sigma\) is applied axial stress, \(\phi\) the angle between the stress axis and the slip-plane normal, and \(\lambda\) the angle between the stress axis and the slip direction. The product \(\cos\phi\cos\lambda\) is the Schmid factor (maximum 0.5 at 45 degrees).

**Critical resolved shear stress (CRSS)** is the resolved shear stress needed to start slip; yielding occurs when \(\tau \ge \tau_{CRSS}\).

**Exam tip:** for a single crystal in tension, the yield stress is \(\sigma_y = \tau_{CRSS}/m\), so the favourably oriented grains yield first - a key link between crystallography and macroscopic strength.

## Quick self-check
1. *Which crystal structure is most ductile and why?* FCC - it has 12 active slip systems on close-packed {111} planes.
2. *Compute the packing factor of FCC.* 4 atoms per cell, \(a = 2\sqrt{2}r\), giving 0.74.
3. *State Schmid's law and define CRSS.* \(\tau = \sigma\cos\phi\cos\lambda\); CRSS is the resolved shear stress required to initiate slip.
