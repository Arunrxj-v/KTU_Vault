# Design Of Machine Elements-I (ME401) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Springs store and release energy, absorb shock and maintain force. This module covers the classification and materials of springs, the stress and deflection analysis of helical springs, and the design of leaf springs including nipping.

## Springs: classification and materials
- Classification: helical compression, tension and torsion springs, leaf springs, disc springs, spiral springs and flat springs.
- Materials: music wire, oil-tempered wire, chrome-vanadium and chrome-silicon steels, stainless steel and phosphor bronze.
- Material properties needed: high elastic limit, fatigue strength, toughness and good surface finish.

## Helical springs: stresses and deflection
- Axial load W on a spring of mean coil diameter D and wire diameter d:
  - Direct shear τ = 8WD/(πd³).
  - Wahl factor K = (4C − 1)/(4C − 4) + 0.615/C, where C = D/d (spring index).
  - Maximum shear τmax = K·8WD/(πd³).
- Deflection δ = 8WD³N/(Gd⁴), where N is the number of active coils and G the shear modulus.
- Stiffness (spring rate) k = Gd⁴/(8D³N).
- Curvature effect: the inner side of the coil has higher stress; the Wahl factor corrects for both direct shear and curvature.
- Resilience: strain energy per unit volume; higher resilience means more energy stored.
- Static and fatigue loading: springs in service often fail in fatigue at the inner surface.
- Surging and critical frequency: the natural frequency should not coincide with the excitation frequency.
- Concentric springs: two springs nested to increase load capacity and provide redundancy.
- End construction: plain, plain ground, squared, squared and ground; it affects the number of active coils.
**Exam tip:** Remember C = D/d; a small C means high curvature stress, and practically C should be 4–12.

## Leaf springs
- Flat springs and semi-elliptical laminated leaf springs carry bending loads.
- Design: bending stress σ = 6WL/(n b t²) for leaves of equal length, where n is the number of leaves, b width and t thickness; the spring rate follows from the load–deflection relation.
- Nipping: leaves are pre-stressed by giving them different initial curvatures so that they fit together only under load; it distributes stress more evenly and improves fatigue life.

## Quick self-check
1. Define spring index. → C = D/d, the ratio of mean coil diameter to wire diameter.
2. Why is the Wahl factor used? → To account for direct shear and curvature effects in the wire.
3. What is nipping in leaf springs? → Pre-stressing leaves with different curvatures so they share load better.
