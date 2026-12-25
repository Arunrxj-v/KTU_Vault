# ELECTROMAGNETICS (ECT302) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
When an electromagnetic wave meets a boundary between two media, part of it is reflected and part transmitted. This module derives the reflection and transmission coefficients for normal and oblique incidence, for both parallel and perpendicular polarization, and identifies special angles such as the Brewster angle. It then quantifies the energy carried by a wave through the Poynting vector and its theorem.

## Reflection and Refraction at Boundaries - Normal Incidence
For a wave travelling from medium 1 (η1) into medium 2 (η2), define:

Γ = (η2 − η1)/(η2 + η1),   τ = 2η2/(η2 + η1)

- Γ can be negative (a phase reversal of E) when η2 < η1, for example going from a denser dielectric into air.
- τ = 1 + Γ always holds for the electric field.
- Power conservation: |Γ|² + (η1/η2)|τ|² = 1.

Standing waves form in medium 1 from the interference of incident and reflected waves; the standing wave ratio is SWR = (1 + |Γ|)/(1 − |Γ|).

**Exam tip:** For a perfect conductor η2 = 0, hence Γ = −1 and τ = 0 - total reflection with a 180° phase reversal.

## Oblique Incidence: Snell's Law
For a wave hitting the boundary at angle θi:

- The angle of reflection equals the angle of incidence.
- Snell's law of refraction: n1 sin θi = n2 sin θt, or equivalently

  sin θt / sin θi = √(ε1 μ1) / √(ε2 μ2) ≈ √(εr1/εr2)

- Going from a denser to a rarer medium, total internal reflection occurs beyond the critical angle sin θc = n2/n1 = √(εr2/εr1).

## Perpendicular (Horizontal) Polarization
E is perpendicular to the plane of incidence (the plane containing the normal and the propagation direction). The reflection coefficient is

Γ⊥ = (η2 cos θi − η1 cos θt) / (η2 cos θi + η1 cos θt)

- For normal incidence (θi = 0) this reduces to the normal-incidence formula.
- For two non-magnetic dielectrics Γ⊥ is never zero (except at grazing incidence), so there is no Brewster angle for this polarization.

## Parallel (Vertical) Polarization
E lies in the plane of incidence. Then

Γ∥ = (η1 cos θi − η2 cos θt) / (η1 cos θi + η2 cos θt)

and this coefficient *can* vanish.

## Brewster Angle
The Brewster angle θB is the angle of incidence at which there is no reflected wave for a given polarization. For parallel polarization at a non-magnetic interface (μ1 = μ2):

tan θB = √(εr2/εr1) = n2/n1

and the reflected and transmitted rays are then at 90°. Example: air → glass with n2 ≈ 1.5 gives θB ≈ 56.3°.

**Exam tip:** Remember that the Brewster angle exists for parallel polarization only in the usual non-magnetic case, and that tan θB = n2/n1.

## Power Density of an EM Wave
In a lossy medium the time-average power density is

Pave = ½ Re(E × H*) W/m²

For a plane wave this equals |E0|²/(2η) in the propagation direction. In a good conductor the power decays exponentially with depth, so the loss in a slab of surface area A is Rs|H|²A/2.

## Poynting Vector Theorem
Define the Poynting vector P = E × H (W/m²) as the instantaneous power flow per unit area. Its time average over a period is Pavg = ½ Re(E × H*).

The Poynting theorem, obtained from Maxwell's equations:

−∮ (E × H)·dS = ∫ (∂/∂t)(½μH² + ½εE²) dv + ∫ σE² dv

In words: the net power entering a volume equals the rate of increase of stored electric and magnetic energy plus the ohmic dissipated power. It is the electromagnetic statement of conservation of energy.

**Exam tip:** Reading the theorem term by term - inflow, stored energy, dissipated power - earns marks even when the algebra is long.

## Quick self-check
1. *What is the reflection coefficient at a perfect conductor?* - Γ = −1 for E, i.e. total reflection with a phase reversal.
2. *Brewster angle for air-glass with n2 = 1.5?* - θB = arctan(1.5) ≈ 56.3°, for parallel polarization.
3. *What does the Poynting vector represent?* - The instantaneous power flow per unit area carried by the electromagnetic field.
