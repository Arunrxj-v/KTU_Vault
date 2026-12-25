# Network Theory (PCECT205) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers network functions for single- and two-port networks, pole-zero concepts, and the four classical two-port parameter sets with their reciprocity, symmetry and interconnection properties.
## Network functions
- For a one-port, the driving point function is Z_in(s) = V(s)/I(s) or Y_in(s) = I(s)/V(s).
- For a two-port, transfer functions relate output to input, e.g. voltage transfer V₂/V₁, current transfer I₂/I₁, transfer impedance V₂/I₁.
- They are rational functions of s with real coefficients for real networks.
## Properties of driving point and transfer functions
- Driving point impedance of a passive network has poles and zeros in the left half-plane or on the imaginary axis (positive-real function), and Re Z(jω) ≥ 0.
- Transfer functions may have zeros anywhere, but poles must be stable for bounded responses.
## Poles and zeros, pole-zero plot
- Poles are roots of the denominator; zeros are roots of the numerator.
- The pole-zero plot marks them in the complex s-plane (poles ×, zeros ○).
- Poles govern the natural response (stability); zeros shape the forced response and frequency behaviour.
## Two-port parameters
- Z parameters: V₁ = z₁₁I₁ + z₁₂I₂; V₂ = z₂₁I₁ + z₂₂I₂ (open-circuit measurements).
- Y parameters: I₁ = y₁₁V₁ + y₁₂V₂; I₂ = y₂₁V₁ + y₂₂V₂ (short-circuit measurements).
- Hybrid (h) parameters: V₁ = h₁₁I₁ + h₁₂V₂; I₂ = h₂₁I₁ + h₂₂V₂ (useful for transistors).
- Transmission (ABCD): [V₁; I₁] = [A B; C D][V₂; −I₂] (useful for cascades).
## Reciprocity and symmetry
- Reciprocal network (passive, no dependent sources): z₁₂ = z₂₁, y₁₂ = y₂₁, h₁₂ = −h₂₁, AD − BC = 1.
- Symmetrical network (input and output ports interchangeable): z₁₁ = z₂₂, y₁₁ = y₂₂, A = D, h₁₁h₂₂ − h₁₂h₂₁ = 1.
## Interrelationships and connections
- Given one parameter set, convert using the defining equations (e.g. [y] = [z]⁻¹).
- Series connection: [z] = [z_a] + [z_b].
- Parallel connection: [y] = [y_a] + [y_b].
- Cascade connection: [ABCD] = [ABCD_a][ABCD_b].
**Exam tip:** most conversion problems are just solving two linear equations; write them in matrix form.
## Quick self-check
1. Condition for a reciprocal network in z parameters? z₁₂ = z₂₁.
2. Condition for symmetry in ABCD parameters? A = D.
3. How do two-ports combine in cascade? Multiply their ABCD matrices.
