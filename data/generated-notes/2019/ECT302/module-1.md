# ELECTROMAGNETICS (ECT302) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module rebuilds the mathematical language of electromagnetics: the three orthogonal coordinate systems and the vector operators gradient, divergence and curl. It then reviews the three experimental laws - Coulomb, Gauss and Ampere - and applies them to compute the capacitance and inductance of common transmission structures. Finally it introduces potentials and the Laplace/Poisson formulation used to solve for field distributions.

## Coordinate Systems
- **Rectangular (Cartesian) (x, y, z):** unit vectors ax, ay, az have constant direction; dl = dx ax + dy ay + dz az; dv = dx dy dz.
- **Cylindrical (ρ, φ, z):** aρ and aφ change direction with φ; dl = dρ aρ + ρ dφ aφ + dz az; dv = ρ dρ dφ dz.
- **Spherical (r, θ, φ):** dl = dr ar + r dθ aθ + r sinθ dφ aφ; dv = r² sinθ dr dθ dφ.

Conversion formulas allow a point or a vector to be moved between systems.

**Exam tip:** Remember the metric coefficients (1, ρ, 1) for cylindrical and (1, r, r sin θ) for spherical - most marks are lost there.

## Vector Calculus: Gradient, Divergence, Curl
- **Gradient** ∇V: a vector giving the direction and rate of maximum increase of a scalar field. In Cartesian: (∂V/∂x) ax + (∂V/∂y) ay + (∂V/∂z) az.
- **Divergence** ∇·A: a scalar measuring flux density per unit volume - "source strength". For instance, ∇·B = 0 expresses the absence of magnetic monopoles.
- **Curl** ∇×A: a vector measuring circulation per unit area - the rotation of the field.

Two identities matter: ∇·(∇×A) = 0 and ∇×(∇V) = 0. The divergence theorem converts a volume integral of divergence into a closed-surface flux integral; Stokes' theorem converts a curl surface integral into a line integral.

## Coulomb's Law and Gauss's Law
Coulomb's law for two point charges in free space:

F = (1 / 4πε0) · (Q1 Q2 / R²) aR,   with ε0 ≈ 8.854 × 10⁻¹² F/m

Gauss's law:

∮ D · dS = Qenc  (integral form),   ∇·D = ρv  (point form),   D = ε0 E

It is useful for symmetric charge distributions - sphere, infinite line, infinite sheet - where the field can be pulled out of the integral.

**Exam tip:** For an infinite line charge Gauss's law gives E = ρL/(2περ) aρ; for an infinite sheet E = ρs/(2ε0) - memorize both.

## Ampere's Current Law
∮ H · dl = Ienc,   ∇×H = J

For an infinite straight conductor H = I/(2πρ) aφ. In magnetostatics ∇·B = 0 and B = μ0 H.

## Capacitance and Inductance of Two-Wire Line and Coaxial Cable
Method: assume a charge (or current), find E (or H) by Gauss (or Ampere), integrate to get V (or flux), then take the ratio.

- **Two-wire line** (radius a, separation d): C = πε / ln(d/a) per unit length; L = (μ/π) ln(d/a).
- **Coaxial cable** (inner radius a, outer b): C = 2πε / ln(b/a); L = (μ/2π) ln(b/a).

**Exam tip:** For a uniform line LC = με - a quick check on your algebra.

## Magnetic Scalar and Vector Potential
- **Magnetic vector potential A:** B = ∇×A with ∇·A = 0 (Coulomb gauge). For a current element A = μ0 I dl / (4πR).
- **Magnetic scalar potential Vm:** valid where J = 0, with H = −∇Vm.
- A simplifies flux computation: ψ = ∮ A · dl.

## Poisson's and Laplace Equations
Substituting E = −∇V into ∇·D = ρv gives:

∇²V = −ρv/ε   (Poisson's equation)

and where there is no charge (ρv = 0):

∇²V = 0   (Laplace's equation)

In Cartesian coordinates ∇²V = ∂²V/∂x² + ∂²V/∂y² + ∂²V/∂z².

## Determination of Voltage and Electric Field Using Laplace and Poisson's Equation
1. Choose the coordinate system that matches the boundaries.
2. Solve the PDE by direct integration (or separation of variables).
3. Apply boundary conditions (V = V0 on a conductor, etc.) to fix the constants.
4. Recover E = −∇V.

Example: between parallel plates separated by d with V(0) = 0 and V(d) = V0, the one-dimensional Laplace equation gives V = V0 x/d and E = −(V0/d) ax - a uniform field, as expected.

**Exam tip:** Show the general solution first and then apply boundary conditions explicitly - method marks are usually awarded for that.

## Quick self-check
1. *What does the curl of a gradient equal?* - Zero, identically - which is why E = −∇V is consistent with ∇×E = 0 in electrostatics.
2. *Capacitance per unit length of a coaxial cable with inner radius a and outer b?* - C = 2πε / ln(b/a).
3. *Where does Laplace's equation hold?* - In a charge-free region (ρv = 0) of a homogeneous medium.
