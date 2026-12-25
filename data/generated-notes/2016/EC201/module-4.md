# NETWORK THEORY (EC201) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
A two-port network is described by terminal relations pairing two of the four variables V₁, I₁, V₂, I₂. Different parameter sets suit different applications, and all of them are inter-convertible.

## Impedance, admittance, hybrid and transmission parameters
- Z (open-circuit): [V₁; V₂] = [z₁₁ z₁₂; z₂₁ z₂₂][I₁; I₂], where z₁₁ = V₁/I₁ at I₂ = 0 and z₂₁ = V₂/I₁ at I₂ = 0.
- Y (short-circuit): [I₁; I₂] = [y][V₁; V₂], with Y = Z⁻¹.
- Hybrid h: [V₁; I₂] = [h₁₁ h₁₂; h₂₁ h₂₂][I₁; V₂] - used for transistors: h₁₁ = input impedance, h₂₁ = current gain.
- Transmission ABCD: [V₁; I₁] = [A B; C D][V₂; −I₂] - cascade of networks means multiplying their matrices.
- Reciprocity: z₁₂ = z₂₁, y₁₂ = y₂₁, AD − BC = 1, h₁₂ = −h₂₁.
- Symmetry: z₁₁ = z₂₂, y₁₁ = y₂₂, A = D, and h₁₁h₂₂ − h₁₂h₂₁ = 1.

## Interrelationships
Given one set, the others follow by algebra. With Δz = z₁₁z₂₂ − z₁₂z₂₁:
- y₁₁ = z₂₂/Δz, y₁₂ = −z₁₂/Δz, y₂₁ = −z₂₁/Δz, y₂₂ = z₁₁/Δz.
- From Z to ABCD: A = z₁₁/z₂₁, B = Δz/z₂₁, C = 1/z₂₁, D = z₂₂/z₂₁.

## Interconnection of two-port networks
- Series: Z = Z_a + Z_b, valid when the same current flows through both ports of each network (port condition satisfied).
- Parallel: Y = Y_a + Y_b, valid when the same voltage appears at each port.
- Cascade: ABCD = ABCD_a × ABCD_b.
**Exam tip:** use Z for series, Y for parallel and ABCD for cascade; check the port condition when the interconnection is asked about.

## T and π equivalents
Any reciprocal two-port can be represented by a T network (Z_a, Z_b, Z_c) or a π network.
- T: Z_c = z₁₂, Z_a = z₁₁ − z₁₂, Z_b = z₂₂ − z₁₂.
- π: Y_c = −y₁₂, Y_a = y₁₁ + y₁₂, Y_b = y₂₂ + y₁₂.

## Image impedance, characteristic impedance and propagation constant
- Image impedances match the network at both ports simultaneously: Z_i1 = √(AB/(CD)) and Z_i2 = √(BD/(AC)).
- For a symmetrical network (A = D), the characteristic impedance is Z₀ = √(B/C).
- Propagation constant γ = α + jβ with cosh γ = A (symmetrical case), so γ = ln(A + √(A² − 1)); sinh γ = √(BC).
- α is the attenuation in nepers (dB = 8.686 α), β is the phase shift in radians.
- Derivation is not required for the exam, but the definitions and formulas are.

## Quick self-check
1. What is the reciprocity condition in ABCD parameters? - AD − BC = 1.
2. Which parameter set is used for cascaded two-port networks? - ABCD (transmission) parameters, multiplied in cascade order.
3. What is the characteristic impedance of a symmetrical two-port? - Z₀ = √(B/C).
