# Dynamics And Design Of Machinery (MET304) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 4 applies fatigue theory to shaft design and then treats riveted joints. It compares the Soderberg and Goodman criteria and shows how a riveted joint is checked for every possible failure mode.

## Fatigue design criteria
- Endurance limit σ_e is the stress amplitude a material can sustain for a very large number of cycles; it is reduced by surface finish, size, load type, temperature and reliability (modifying factors k_a...k_f).
- Mean stress σ_m and alternating stress σ_a are combined with an equivalent stress.
- Soderberg line: σ_a/σ_e + σ_m/σ_y = 1/n (conservative, uses yield strength).
- Goodman line: σ_a/σ_e + σ_m/σ_u = 1/n (less conservative, uses ultimate strength).
- Modified Goodman adds the yield check σ_a + σ_m ≤ σ_y/n.
- Example: for a shaft under varying torque and bending moment, compute the mean and alternating von Mises stresses, then apply the chosen criterion to find the diameter.
**Exam tip:** sketch the Soderberg and Goodman lines on a σ_m–σ_a diagram and note which is more conservative.

## Riveted joints
- A riveted joint can fail by: tension of the plate between holes, shear of a rivet, crushing of the rivet or plate, and tearing of the cover plate.
- Single/double riveting and lap/butt joints with one or two cover plates differ in load path and eccentricity.
- Efficiency η = strength of the joint / strength of the solid plate = (minimum of the failure loads) / (p t σ_t).
- Design: choose rivet diameter d from the plate thickness (for example d = 6√t), find pitch from the strongest failure mode, and check each mode.
- Advantages over welded joints: no heat distortion, easy inspection, and good fatigue performance in some structures; disadvantages are added weight and holes that reduce section.
**Exam tip:** calculate all failure loads and take the smallest; that governs the joint.

## Bearing and tearing checks
- Crushing stress of the rivet or plate is σ_c = P/(d t) per rivet, where t is the plate thickness.
- Tearing strength of the plate between holes is P_t = (p − d) t σ_t for one pitch p.
- Bearing failure often governs when the plate is thin and the rivet diameter is large.
**Exam tip:** compute each failure load with consistent units and take the minimum.

## Quick self-check
1. Write the Soderberg equation. Answer: σ_a/σ_e + σ_m/σ_y = 1/n.
2. Which is more conservative, Soderberg or Goodman? Answer: Soderberg.
3. List three riveted-joint failure modes. Answer: plate tearing, rivet shear and rivet/plate crushing.
