# Fluid Machinery (MET206) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 4 combines centrifugal pumps, axial-flow compressors and reciprocating compressors. It covers pump operating arrangements, the velocity-triangle analysis of turbomachines, and the thermodynamic work of compression with and without clearance.

## Centrifugal pumps in series and parallel
- Series operation: the same discharge passes through both pumps, so heads add (H = H₁ + H₂). Used when the system needs a higher head.
- Parallel operation: both pumps deliver into a common header at the same head, so discharges add (Q = Q₁ + Q₂). Used for large or variable demand and as a standby.
- Characteristic curves at constant speed: head versus discharge (falling), power versus discharge (rising), and efficiency versus discharge (a hill with a best-efficiency point).
- The operating point is the intersection of the pump curve and the system curve H_sys = H_st + kQ².
**Exam tip:** sketch the combined curve for each arrangement before comparing with the system curve.

## Axial-flow compressors
- Air flows essentially parallel to the axis through alternating rotor and stator blade rows; each stage gives a small pressure rise but passes a large mass flow.
- Velocity diagram: absolute velocity, relative velocity and blade speed form the inlet and outlet triangles; work per stage = u(V_w2 − V_w1).
- Preferred in aerospace applications because of high mass flow, compact frontal area, high efficiency at the design point and smooth integration with jet engines.
- Disadvantages: narrow operating range, susceptibility to stall and surge at low flow.
**Exam tip:** draw the velocity diagram and mark rotor and stator blade angles.

## Reciprocating compressors: work done
- Without clearance: W = [n/(n−1)] P₁V₁[(P₂/P₁)^((n−1)/n) − 1] per cycle for polytropic compression; n = γ for isentropic.
- With clearance volume V_c: W = [n/(n−1)] P₁(V₁ − V₄)[(P₂/P₁)^((n−1)/n) − 1], where (V₁ − V₄) is the effective swept volume.
- Volumetric efficiency η_v = (V₁ − V₄)/(V₁ − V₃); clearance ratio C = V_c/V_s reduces η_v ≈ 1 + C − C(P₂/P₁)^(1/n).
- Multi-stage compression with intercooling reduces work and limits delivery temperature.
**Exam tip:** the clearance volume does not change the work per unit effective volume but reduces the volume actually delivered.

## Quick self-check
1. How do heads combine in series pumps? Answer: H = H₁ + H₂ at the same Q.
2. Why are axial compressors used in aircraft engines? Answer: high mass flow with a compact, efficient design.
3. Write the compressor work expression without clearance. Answer: W = [n/(n−1)]P₁V₁[(P₂/P₁)^((n−1)/n) − 1].
