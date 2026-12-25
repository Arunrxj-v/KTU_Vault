# Machine Tools And Digital Manufacturing (ME303) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces metal cutting: tool geometry, the mechanics of chip formation, cutting-force analysis by Merchant's theory, heat and wear, tool life and the economics of machining, including cutting fluids.

## Tool nomenclature
**Definition:** the cutting tool geometry is described by rake angle, clearance (relief) angle, cutting-edge angle, end-cutting-edge angle, nose radius and depth of cut.

- **Back rake angle** controls chip flow and cutting force; positive rake gives a sharp, low-force edge, negative rake gives a stronger edge for interrupted cuts.
- **Relief angle** prevents rubbing between the flank and the work.
- **Nose radius** improves surface finish but increases forces.

The attributes of feed and tool geometry determine the surface roughness obtainable: theoretical roughness \(R_a \approx f^2/(32 r)\) for feed \(f\) and nose radius \(r\).

## Orthogonal and oblique cutting
- **Orthogonal (two-dimensional) cutting:** the cutting edge is perpendicular to the cutting velocity - easier to analyse.
- **Oblique (three-dimensional) cutting:** the edge is inclined to the velocity, as in most real turning and milling; chip flows sideways, reducing the effective rake and force per unit width.

## Mechanism of metal removal
The work material deforms in three zones:
1. **Primary deformation zone** - shear ahead of the tool, where the chip is formed.
2. **Secondary deformation zone** - chip slides over the rake face, generating friction and heat.
3. **Tertiary zone** - rubbing of the flank on the machined surface.

## Chip formation and chip breakers
Chip types:
- **Continuous chip** - ductile material, good finish, but can tangle.
- **Discontinuous chip** - brittle materials or low speed; good finish in brittle work.
- **Continuous chip with built-up edge (BUE)** - high friction and pressure cause welding of work material to the tool; the BUE breaks away and roughens the surface.

Chip breakers curl and break long chips for safety and automation.

## Merchant's theory
The force circle resolves the cutting force \(F_c\) and thrust \(F_t\) into shear-plane and rake-face components:
- Shear angle: \(2\phi + \beta - \alpha = 90^\circ\) (Merchant), where \(\beta\) is the friction angle and \(\alpha\) the rake angle.
- Friction coefficient on the rake face: \(\mu = \tan\beta = \frac{F_t + F_c\tan\alpha}{F_c - F_t\tan\alpha}\).
- Shear stress: \(\tau_s = \frac{(F_c\cos\phi - F_t\sin\phi)\sin\phi}{t\,w}\), with uncut thickness \(t\) and width \(w\).
- Work done \(= F_c V\); power \(P = F_c V\) and specific energy \(= P/MRR\).

**Exam tip:** Merchant's relation predicts the shear angle; deviations at low speed come from BUE and strain-rate effects.

## Cutting forces, power and simple problems
For turning, \(F_c\) is measured (dynamometer) or estimated from specific cutting pressure \(k_c\): \(F_c \approx k_c\, t\, w\). Cutting power \(P_c = F_c V\); feed power \(P_f = F_f \cdot fN\). Motor power \(= P_c/\eta\).

## Friction and tool materials
Friction on the rake face is high (often sticking friction over part of the contact). Tool materials evolved from high-carbon steel to HSS, cemented carbides, coated carbides, ceramics, CBN and diamond - each trading toughness against hot hardness and wear resistance.

## Thermal aspects
Heat is generated in the shear and rake-face friction zones; temperature rises with speed and affects tool wear and surface integrity. Cutting fluids remove heat, lubricate and flush chips.

## Tool wear, tool life and economics
- Wear types: flank wear (VB), crater wear, notch wear, chipping and thermal cracking.
- Mechanisms: abrasion, adhesion, diffusion, oxidation and plastic deformation.
- **Taylor's tool life equation:** \(V T^n = C\) (n about 0.1-0.15 for HSS, 0.2-0.4 for carbide, higher for ceramics).
- Factors: work hardness, tool material/geometry, cutting speed (dominant), feed, depth of cut, coolant.
- Economics: optimum speed balances machining time against tool cost.

## Quick self-check
1. *State Merchant's shear-angle relation.* \(2\phi + \beta - \alpha = 90^\circ\).
2. *Give Taylor's tool life equation.* \(V T^n = C\); speed and life trade off, with \(n\) depending on tool material.
3. *Why does a built-up edge degrade the surface?* Work material welds to the tool and later breaks away, leaving a rougher surface and changing the effective geometry.
