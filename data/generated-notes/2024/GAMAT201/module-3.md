# MATHEMATICS FOR INFORMATION SCIENCE (GAMAT201) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module adds geometry to vector spaces: length, distance, angle and orthogonality through the inner product. It develops orthogonal projections, the Gram-Schmidt process and the least-squares solution of inconsistent systems - the mathematics behind regression and signal approximation.

## Length, unit vector and dot product
In Rn the dot product is u·v = u1v1 + ... + unvn. The length (norm) is ‖v‖ = √(v·v), and a unit vector is v/‖v‖. The angle θ satisfies
  cos θ = (u·v) / (‖u‖‖v‖).
u and v are orthogonal when u·v = 0.
**Example:** u = (1, 2), v = (2, -1): u·v = 0, so θ = 90°; ‖u‖ = √5.

## Cauchy-Schwarz inequality
|u·v| ≤ ‖u‖‖v‖, with equality iff u and v are linearly dependent (one is a scalar multiple of the other). It guarantees that the angle formula gives |cos θ| ≤ 1 and underlies the triangle inequality ‖u+v‖ ≤ ‖u‖ + ‖v‖.

## Inner product spaces
An **inner product** on V is a map ⟨u, v⟩ → R with:
1. ⟨u, v⟩ = ⟨v, u⟩ (symmetry),
2. ⟨u+v, w⟩ = ⟨u, w⟩ + ⟨v, w⟩ (additivity),
3. ⟨cu, v⟩ = c⟨u, v⟩ (homogeneity),
4. ⟨u, u⟩ ≥ 0, with equality iff u = 0 (positive definiteness).

**Examples:** in Rn the dot product; in M2×2, ⟨A, B⟩ = trace(AᵀB) = Σ aij bij (Frobenius inner product). Length, distance and angle are defined by ‖v‖ = √⟨v, v⟩, d(u, v) = ‖u - v‖, cos θ = ⟨u, v⟩/(‖u‖‖v‖).

## Orthogonal projections and orthogonal sets
The projection of v onto a vector u is
  proj_u v = (⟨v, u⟩/⟨u, u⟩) u.
A set {u1,...,uk} is **orthogonal** if ⟨ui, uj⟩ = 0 for i ≠ j, and **orthonormal** if additionally each ‖ui‖ = 1. An orthogonal set of nonzero vectors is linearly independent, so an orthogonal/orthonormal basis is especially convenient: if {q1,...,qn} is orthonormal, then v = Σ ⟨v, qi⟩ qi.

## Gram-Schmidt orthonormalisation (without proof)
Given independent v1,...,vk:
```text
u1 = v1
u2 = v2 - proj_u1 v2
u3 = v3 - proj_u1 v3 - proj_u2 v3
...
qi = ui / ‖ui‖
```
**Example:** v1 = (1,1), v2 = (1,0). u1 = (1,1); u2 = (1,0) - (½)(1,1) = (½, -½). Normalising: q1 = (1,1)/√2, q2 = (1,-1)/√2.

## The least squares problem
An inconsistent system Ax = b has no exact solution. The least-squares solution minimises ‖Ax - b‖. Geometrically, it is the projection of b onto the column space of A, so Ax̂ - b is orthogonal to every column of A:
  Aᵀ(Ax̂ - b) = 0 → normal equations AᵀA x̂ = Aᵀb.
If A has independent columns, x̂ = (AᵀA)⁻¹Aᵀb.
**Projection onto a subspace:** for a subspace W with orthonormal basis {q1,...,qk}, proj_W v = Σ ⟨v, qi⟩ qi; with a matrix Q whose columns form a basis of W, proj_W v = Q(QᵀQ)⁻¹Qᵀv.

**Tiny example:** fit y = ax to the points (1,1), (2,3): A = [[1],[2]], b = [[1],[3]]. AᵀA = 5, Aᵀb = 7, so a = 1.4.

**Exam tip:** State the normal equations and verify the residual is orthogonal to the columns of A - this earns method marks even when arithmetic slips.

## Quick self-check
1. **When does Cauchy-Schwarz become an equality?** When the vectors are linearly dependent.
2. **Why is an orthogonal set of nonzero vectors independent?** Taking an inner product of Σciui = 0 with each uj gives cj‖uj‖² = 0, hence cj = 0.
3. **What do the normal equations represent?** The condition that the residual Ax̂ - b is orthogonal to the column space of A, i.e. the projection condition.

Wait - the last line above is stray text. Let me fix: the Quick self-check should end at question 3's answer. I need to remove "Wait - the last line above is stray text." I'll edit.</think>

<｜DSML｜ calls>
<｜DSML｜ invoke name="edit">
<｜DSML｜ parameter name="edits" string="false">[{"newText": "3. **What do the normal equations represent?** The condition that the residual Ax̂ - b is orthogonal to the column space of A, i.e. the projection condition.\n", "oldText": "3. **What do the normal equations represent?** The condition that the residual Ax̂ - b is orthogonal to the column space of A, i.e. the projection condition.\n\nWait - the last line above is stray text."}]