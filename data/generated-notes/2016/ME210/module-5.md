# Metallurgy And Materials Engineering (ME210) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats failure of metals under repeated and impact loading. It develops fatigue from stress cycles to the S-N curve and fracture mechanics, then compares brittle and ductile fracture and introduces the ductile-to-brittle transition.

## Fatigue basics
**Definition:** fatigue is progressive damage under repeated (cyclic) stress, often below the monotonic yield strength.

- Stress cycle: alternating stress \(\sigma_a\), mean stress \(\sigma_m\), range \(\sigma_r\) and stress ratio \(R = \sigma_{min}/\sigma_{max}\).
- **Primary stress raisers** are geometric features such as notches, keyways, holes and fillets; **secondary raisers** are material and surface features (inclusions, machining marks).
- The **S-N curve** plots stress amplitude versus cycles to failure. Ferrous metals often show an endurance limit; many non-ferrous metals do not, so a fatigue strength at a chosen life is used instead.

**Exam tip:** a fatigue failure begins at a stress concentration, so design corners with generous radii and improve surface finish.

## Factors affecting fatigue strength
- **Stress concentration** - sharp notches lower the effective fatigue limit.
- **Size effect** - larger parts have a higher probability of critical defects.
- **Surface roughness and surface properties** - polishing improves life; decarburisation or plating can reduce it.
- **Surface residual stress** - compressive stresses (shot peening) close cracks and improve life.
- **Temperature** - elevated temperature reduces fatigue resistance; **thermal fatigue** arises from cyclic thermal strains, as in hot forging dies and cutting tools.

Ways to improve fatigue life: better surface finish, shot peening, case hardening, fillets, avoiding sharp changes of section and selecting cleaner alloys.

## Fracture
**Definition:** fracture is separation of a solid into parts under stress.

- **Brittle fracture:** little plastic deformation, cleavage along crystallographic planes, fast crack propagation; energy ∼ surface energy.
- **Ductile fracture:** extensive plastic deformation, microvoid nucleation, growth and coalescence, giving a dimpled surface.

**Griffith theory:** for a crack of length \(2a\) in a plate, brittle fracture occurs when \(\sigma \sqrt{\pi a} \ge \sqrt{2E\gamma_s}\), where \(\gamma_s\) is surface energy. It explains why long cracks reduce strength far more than short ones and why thin sheets are tougher (plane stress) than thick ones.

- Stress raisers concentrate stress at a crack tip.
- Plastic deformation blunts the crack tip and absorbs energy, slowing propagation.
- **Transgranular** fracture cuts through grains; **intergranular** fracture follows grain boundaries (e.g. owing to embrittling elements).
- Impact loading raises strain rate and encourages brittle behaviour; drop-weight and Charpy tests measure absorbed energy.

## Fatigue failure mechanism
Fatigue has three stages: **crack initiation** at the surface or a defect, **crack growth** (Stage I along slip planes, Stage II perpendicular to the principal stress with striations), and final **propagation to fracture** when the remaining section overloads.

Fractography shows a smooth origin, beach marks and a rough final fracture zone. **Fracture toughness** \(K_{IC}\) is a material property measuring resistance to crack growth (definition only here).

**Ductile-to-brittle transition temperature (DBTT)** is the temperature below which a ferrous material fractures in a brittle manner. It is measured by Charpy impact tests and raises concern for structures in cold climates; FCC metals generally do not show the transition.

## Quick self-check
1. *What is the endurance limit?* The stress amplitude below which fatigue life is apparently infinite.
2. *How does a compressive residual surface stress improve fatigue life?* It opposes crack opening, reducing effective stress range.
3. *Why does a long crack reduce strength so sharply?* Griffith theory: fracture stress falls as \(1/\sqrt{a}\), so a longer crack needs much less stress to propagate.
