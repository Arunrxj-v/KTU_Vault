# Processing And Properties Of Materials (RAT201) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module deals with how materials deform plastically and how microstructural features control strength. Slip, twinning, dislocations, and the Hall-Petch relation are the central ideas.

## Slip and twinning
Plastic deformation occurs by the movement of atoms over one another, mainly by slip and twinning.

- Slip: single crystals slip on close-packed planes in close-packed directions; in FCC this is the {111}⟨110⟩ system, giving 12 slip systems.
- Twinning: a portion of the lattice shears to a mirror-related orientation; it occurs where slip is difficult (HCP metals, low temperature, rapid loading).
- Slip is progressive and produces visible offsets; twinning produces a reoriented region with a characteristic boundary.

**Past KTU question:** With neat sketches explain the mechanism of slip and twinning as related to plastic deformation; illustrate plastic deformation by twinning.

**Exam tip:** Slip depends on atomic planes gliding, twinning on a homogeneous shear; twin growth is generally faster than slip but smaller in extent.

## Resolved shear stress and critical resolved shear stress
A tensile stress σ on a single crystal resolves onto a slip plane and slip direction as τ = σ cos φ cos λ, where φ is the angle between the load and the slip-plane normal and λ the angle between the load and the slip direction.

- The factor m = cos φ cos λ is the Schmid factor (maximum 0.5).
- Yielding begins when τ reaches the critical resolved shear stress (CRSS), a material property of the slip system.
- The equation explains why yield stress varies with crystal orientation.

**Past KTU question:** Describe the mechanism of slip in single crystals and explain resolved shear stress and critical resolved shear stress.

**Exam tip:** For a Schmid factor of 0.5, the applied stress at yield equals twice the CRSS.

## Dislocations and the Burgers vector
A dislocation is a line defect whose lattice distortion is described by the Burgers vector b, found by drawing a closed circuit around the dislocation line in a perfect crystal and comparing the closure failure.

- Edge dislocation: b perpendicular to the line, extra half-plane present, climb possible by diffusion.
- Screw dislocation: b parallel to the line, no extra half-plane, cross-slip possible.
- Mixed dislocations have both components; dislocation density in annealed metals is ~10¹⁰ m⁻², rising to 10¹⁵-10¹⁶ m⁻² after heavy deformation.

**Past KTU question:** With a neat sketch of the Burgers vector, distinguish edge and screw dislocations.

**Exam tip:** Edge = glide and climb; screw = glide and cross-slip.

## Strengthening: Hall-Petch relation
The Hall-Petch relation describes the grain-size dependence of yield strength: σ_y = σ_0 + k_y d^(-1/2), where d is the mean grain diameter, σ_0 the friction stress, and k_y the strengthening coefficient.

- Grain boundaries act as barriers to dislocation pile-ups, so smaller grains mean higher strength.
- The relation explains why severe plastic deformation and controlled solidification improve strength.
- It breaks down at very fine grain sizes (Hall-Petch breakdown) where grain-boundary sliding dominates.

**Past KTU question:** Explain Hall-Petch theory.

**Exam tip:** Example - if σ_0 = 100 MPa, k_y = 0.5 MPa·m^{1/2} and d = 25 µm, then σ_y = 100 + 0.5/0.005 = 200 MPa.

## Crystallization
Crystallization from a melt proceeds by nucleation followed by growth.

- Homogeneous nucleation: thermal fluctuations form stable nuclei above a critical radius r* = 2γT_m / (ΔH_f ΔT).
- Heterogeneous nucleation: existing surfaces lower the energy barrier, so it dominates in practice.
- Growth forms a dendritic or cellular structure; the final grain size depends on nucleation rate and cooling rate.

**Past KTU question:** Explain the mechanism of crystallization.

**Exam tip:** Higher undercooling increases both nucleation and growth rates, but nucleation dominates, giving finer grains.

## Quick self-check
1. How many slip systems exist in FCC? - Twelve, from four {111} planes each with three ⟨110⟩ directions.
2. What is the Schmid factor at maximum? - 0.5.
3. Write the Hall-Petch equation. - σ_y = σ_0 + k_y d^(-1/2).
