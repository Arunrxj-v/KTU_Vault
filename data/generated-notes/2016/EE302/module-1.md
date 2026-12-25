# ELECTROMAGNETICS (EE302) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the mathematical language of electromagnetics: the three standard coordinate systems, transformations between them, and the vector calculus operators gradient, divergence and curl. These tools are used throughout the course to express fields, fluxes and circulating effects compactly. Mastering them makes the later study of electrostatics, magnetostatics and wave propagation far easier.

## Rectangular, Cylindrical and Spherical Coordinate Systems
A coordinate system assigns three numbers to every point in space.
- Rectangular (Cartesian): (x, y, z) with unit vectors ax, ay, az; convenient when boundaries are planar.
- Cylindrical: (ρ, φ, z) with aρ, aφ, az; convenient for axial symmetry such as coaxial cables.
- Spherical: (r, θ, φ) with ar, aθ, aφ; convenient for point-charge and radiating-sphere problems.
Each system is orthogonal: a point is the intersection of three mutually perpendicular surfaces, and the differential length element is dl = dx ax + dy ay + dz az, dρ aρ + ρ dφ aφ + dz az, or dr ar + r dθ aθ + r sin θ dφ aφ respectively.

**Exam tip:** Be ready to write a point or a vector in all three systems; this is a frequent short question.

## Coordinate Transformation
Transformation converts a point or a vector from one system to another.
- Coordinate conversion (rectangular to cylindrical): ρ = √(x² + y²), φ = tan⁻¹(y/x), z = z.
- Rectangular to spherical: r = √(x² + y² + z²), θ = cos⁻¹(z/r), φ = tan⁻¹(y/x).
- Unit-vector conversion follows from the geometry, e.g. aρ = ax cos φ + ay sin φ, aφ = −ax sin φ + ay cos φ.
Transforming a vector field requires transforming both its components and its unit vectors; a scalar field needs only the coordinate substitution.

**Exam tip:** A standard problem asks you to express a given field in cylindrical or spherical coordinates.

## Gradient of a Scalar Field
The gradient of a scalar field V is a vector: ∇V = (∂V/∂x)ax + (∂V/∂y)ay + (∂V/∂z)az in rectangular coordinates, with analogous forms in cylindrical and spherical systems.
- It points in the direction of maximum increase of V.
- Its magnitude equals the maximum rate of change per unit length.
- In electromagnetics, E = −∇V relates the electric field to the scalar potential.

**Exam tip:** Remember the minus sign in E = −∇V.

## Divergence of a Vector Field
Divergence of a vector field A is the scalar ∇·A = ∂Ax/∂x + ∂Ay/∂y + ∂Az/∂z in rectangular coordinates.
- It measures the net outward flux per unit volume at a point; its physical interpretation is the strength of a source or sink.
- A solenoidal (divergence-free) field has ∇·A = 0, as for magnetic fields (∇·B = 0).
- In electrostatics, ∇·D = ρv.

## Curl of a Vector Field
Curl is the vector ∇×A, measuring the net circulation per unit area at a point.
- In rectangular coordinates, ∇×A is the determinant with rows ax ay az, ∂/∂x ∂/∂y ∂/∂z, and Ax Ay Az.
- A conservative (irrotational) field has zero curl, e.g. ∇×E = 0 in electrostatics.
- Faraday's law uses the curl: ∇×E = −∂B/∂t.

**Exam tip:** Practise the determinant expansion; it is a common 3-mark question.

## Divergence Theorem
The divergence theorem (Gauss's theorem) states ∮S A·dS = ∫V (∇·A) dV.
- It converts a closed-surface flux integral into a volume integral of divergence.
- It is used to derive Maxwell's equations and to relate the integral and point forms of Gauss's law.
- The surface must be closed and enclose the volume V.

## Stokes' Theorem
Stokes' theorem states ∮L A·dl = ∫S (∇×A)·dS.
- It converts a line integral around a closed contour into a surface integral of curl.
- It is used to derive ∇×H = J from Ampere's circuital law.
- The contour direction and the surface normal obey the right-hand rule.

## Quick self-check
1. Write ∇V in cylindrical coordinates. → ∇V = (∂V/∂ρ)aρ + (1/ρ)(∂V/∂φ)aφ + (∂V/∂z)az.
2. What does zero divergence of a field imply? → The field has no sources or sinks (it is solenoidal).
3. State Stokes' theorem. → ∮L A·dl = ∫S (∇×A)·dS.
