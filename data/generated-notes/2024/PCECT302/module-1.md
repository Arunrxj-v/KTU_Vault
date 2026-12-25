# Solid State Devices (PCECT302) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module reviews the semiconductor physics foundation needed for device analysis: equilibrium carrier statistics, excess-carrier behaviour, and the transport mechanisms of drift and diffusion. Together these concepts explain how current is set up and controlled inside a semiconductor before the junction and transistor behaviour of later modules is considered.

## Equilibrium carrier statistics
In thermal equilibrium the product of electron and hole concentrations is fixed by the law of mass action, n0p0 = ni², while charge neutrality requires n0 + NA⁻ = p0 + ND⁺ in a compensated crystal. The Fermi level EF is the electrochemical potential; for intrinsic material it lies near mid-gap and moves toward a band edge with doping. The density of states N(E) and the Fermi-Dirac function f(E) give carrier densities after integrating over the band.

- Effective mass m* folds the lattice potential into a free-particle-like equation.
- The effective density of states is NC = 2(2πm*nkT/h²)^(3/2), with NV defined similarly for holes.
- n0 = NC exp[−(EC − EF)/kT], p0 = NV exp[−(EF − EV)/kT].

**Exam tip:** Be ready to derive EF from charge neutrality and to compute n0, p0 for a given doping; this is a frequent short-answer calculation.

## Excess carriers and quasi-Fermi levels
Excess carriers are created by photo-generation or injection and removed by recombination (band-to-band, Shockley-Read-Hall through traps, Auger) or by being swept out. Under non-equilibrium a single Fermi level cannot describe both bands, so quasi-Fermi levels EFn and EFp are introduced; their separation gives np = ni² exp[(EFn − EFp)/kT].

- Recombination rate is often R = Δn/τ for small excess.
- Quasi-Fermi levels reduce to the equilibrium EF when the excess is zero.

**Exam tip:** Use quasi-Fermi levels rather than EF to label band diagrams under bias or illumination.

## Drift, mobility and the Hall effect
Drift is directed motion in an electric field: v = μE, with drift current densities Jn = qnμnE and Jp = qpμpE. Conductivity is σ = q(nμn + pμp). Mobility falls with increasing doping (impurity scattering) and, above room temperature, with increasing temperature (lattice scattering); at low temperature ionised-impurity scattering dominates.

The Hall effect applies a magnetic field Bz transverse to a current Jx. The Hall field is Ey = RH Jx Bz, with Hall coefficient RH = −1/(qn) for n-type and +1/(qp) for p-type; the sign reveals the majority carrier type and the magnitude gives carrier concentration.

**Exam tip:** Remember the sign convention: electrons give a negative Hall coefficient.

## Diffusion, Einstein relation and continuity
Diffusion moves carriers down a concentration gradient: Jn,diff = qDn dn/dx and Jp,diff = −qDp dp/dx. The Einstein relation D/μ = kT/q links diffusion and mobility. The total current combines drift and diffusion:
Jn = qnμnE + qDn dn/dx, Jp = qpμpE − qDp dp/dx.

The continuity equations express charge conservation:
∂n/∂t = (1/q) ∂Jn/∂x + (Gn − Rn),
∂p/∂t = −(1/q) ∂Jp/∂x + (Gp − Rp).

Poisson's equation ∇·E = ρ/ε relates field to net charge. The diffusion length L = √(Dτ) is the average distance a carrier diffuses before recombining; current can also be written in terms of the gradient of the quasi-Fermi levels.

**Exam tip:** The diffusion length formula and the Einstein relation are standard derivations; know how L changes when the lifetime doubles.

## Quick self-check
1. What is the law of mass action? In equilibrium n0p0 = ni².
2. How does the Hall coefficient identify carrier type? Its sign is negative for electrons and positive for holes.
3. Why is a quasi-Fermi level needed under injection? A single equilibrium Fermi level cannot describe unequal electron and hole populations.
