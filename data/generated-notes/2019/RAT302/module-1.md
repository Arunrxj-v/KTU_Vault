# Design Of Machine Elements (RAT302) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 1 covers the design process, the use of standards and preferred numbers, material selection, factor of safety, and impact loading. These ideas recur in every later module, where they are applied to shafts, joints, springs and bearings.

## Design process

The design process moves through need recognition, problem definition, synthesis, analysis, selection, prototyping and manufacture. Each stage is iterative: a first layout is analysed, modified and checked again until the specification is met.

**Past KTU question:** Discuss the steps in the design process and define factor of safety. Why is it important?

- Recognise the need and write a specification (loads, life, cost, environment).
- Generate concepts and choose a configuration.
- Analyse stresses, deflections and failure modes.
- Select materials and dimensions, then draw and document.
- Prototype, test and refine before production.

**Exam tip:** List the stages in order with one sentence each; this is usually a short essay question.

## Standards in design

**Past KTU question:** What are standards in design? Explain with two examples.

A standard is an agreed technical specification for dimensions, materials, testing or terminology. It lets parts from different makers fit together and gives designers proven data.

- Examples: ISO metric screw threads (for example M20), rolling bearing boundary dimensions (ISO 15), steel grades such as Fe 400, and slip gauge sets.
- Advantages: interchangeability, reduced design time, quality assurance, safety and easier procurement.

## Preferred numbers

**Past KTU question:** What are preferred numbers? Explain their importance in the design process.

Preferred numbers are a geometric series (Renard series R5, R10, R20, R40) used to choose sizes, capacities and speeds. Each value is a roughly constant ratio above the previous one, so a range is covered with few values. They reduce variety, simplify inventory and let an engineer step up or down a size without inventing arbitrary dimensions.

## Material properties and factor of safety

Static design uses yield strength for ductile materials and ultimate strength for brittle ones. The factor of safety is

n = failure stress / allowable stress = ultimate load / working load.

It accounts for uncertainty in loads, material scatter, manufacturing tolerances, stress concentrations and the consequences of failure. A higher n is chosen for brittle materials, impact or fatigue loads, and dangerous applications.

## Impact loading

When a load is applied suddenly, the work done by the falling weight is stored as strain energy. For an axial member of area A, length L and modulus E, struck by a weight P falling through height h:

σ = (P/A) [1 + √(1 + 2hAE/(PL))]

and the impact factor is 1 + √(1 + 2hAE/(PL)).

**Past KTU question:** A 200 mm long rectangular bar with thickness twice the width is struck by a 2 kN load falling 20 mm; allowable stress 125 MPa, E = 200 GPa. Find the dimensions.

With t = 2b, A = 2b². Substituting and solving gives A ≈ 3.7 × 10⁻⁵ m², so b ≈ 4.3 mm and t ≈ 8.6 mm. The same energy equation solves rod-impact problems where stress is limited and diameter is unknown: σ²AL/(2E) = P(h + δ).

**Exam tip:** For impact problems always equate energy, P(h + δ) = σ²AL/(2E), instead of applying the load statically; then check the impact factor to see how much the stress is amplified.

## Quick self-check

1. Name two benefits of standards in design. Answer: interchangeability and reduced design effort.
2. Define factor of safety. Answer: the ratio of failure stress or load to allowable stress or working load.
3. Write the impact factor for axial impact. Answer: 1 + √(1 + 2hAE/(PL)).
