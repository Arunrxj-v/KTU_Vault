# Design Of Machine Elements-I (ME401) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Failure theories predict when a component yields or fractures under combined stresses, while fatigue considerations cover repeated loading. This module covers the five classical theories of failure, shock and impact loads, fatigue, endurance limit and the factor of safety.

## Theories of failure
- Guest's theory (maximum shear stress / Tresca): failure when σ1 − σ3 = fy. Conservative for ductile materials.
- Rankine's theory (maximum principal stress): failure when σ1 = fy (or |σ3| = fy). Suitable for brittle materials.
- St. Venant's theory (maximum principal strain): failure when ε1 = [σ1 − ν(σ2 + σ3)]/E reaches fy/E.
- Haigh's theory (maximum strain energy): failure based on total strain energy per unit volume.
- Von Mises–Hencky theory (maximum distortion energy): σ' = sqrt(0.5[(σ1 − σ2)² + (σ2 − σ3)² + (σ3 − σ1)²]) = fy.
**Exam tip:** For ductile materials prefer von Mises (Tresca is conservative); for brittle materials use Rankine.

## Shock and impact loads
- Impact loads produce stresses much larger than the same load applied gradually.
- For a weight W dropped through height h onto a member of static deflection δ: dynamic load = W(1 + sqrt(1 + 2h/δ)).
- Strain energy absorbed: U = 0.5 P δ.
- Impact-resistant design uses ductile, tough materials with low stress concentration.

## Fatigue loading and endurance limit
- Fatigue failure occurs under repeated or alternating stresses well below the yield strength, often starting at a stress concentration.
- S–N curve: stress amplitude versus number of cycles; below the endurance limit the life is considered infinite for steels.
- Endurance limit of the specimen S'e is corrected by Marin factors: Se = ka·kb·kc·kd·ke·kf·S'e.
  - ka surface finish, kb size, kc load type, kd temperature, ke reliability, kf miscellaneous effects.
- Factors affecting endurance limit: surface finish, size, type of loading, temperature, stress concentration, environment, reliability and residual stress.

## Factor of safety
- n = fy/σmax for static ductile failure, or n = fult/σmax for brittle materials.
- For fatigue: n = Se/σa (or Goodman/Soderberg relationships when a mean stress is present).

## Quick self-check
1. Which theory suits brittle materials? → Rankine's maximum principal stress theory.
2. Give the von Mises equivalent stress expression. → σ' = sqrt(0.5[(σ1−σ2)² + (σ2−σ3)² + (σ3−σ1)²]).
3. Why does surface finish reduce endurance limit? → Rough surfaces act as stress raisers and promote crack initiation.
