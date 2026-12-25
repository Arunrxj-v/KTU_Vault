# Advanced Control Systems (EET401) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
To control a plant through its states, we must know whether those states can be driven (controllability) and observed (observability). This module presents the tests, duality, pole-placement feedback design, and observer design.

## Controllability and observability
- **Controllability:** the system can be driven from any initial state to any final state in finite time. The controllability matrix is **Qc = [B AB A²B ... A^{n−1}B]**; the system is controllable iff rank(Qc) = n.
- **Observability:** the initial state can be determined from output measurements. The observability matrix is **Qo = [C; CA; ...; CA^{n−1}]**; observable iff rank(Qo) = n.

## Kalman, Gilbert and PBH tests
- **Kalman:** rank of Qc or Qo as above.
- **Gilbert:** examine the input and output connection matrices in the diagonal/Jordan form - uncontrollable modes have zero input connection, unobservable modes zero output connection.
- **PBH (Popov-Belevitch-Hautus):** rank[λI − A, B] = n for every eigenvalue λ (controllability); rank[(λI − A)ᵀ, Cᵀ]ᵀ = n (observability). Especially useful for distinct eigenvalues.

## Duality principle
(A, B) is controllable iff (Aᵀ, Bᵀ) is observable; the dual system (Aᵀ, Cᵀ, Bᵀ, Dᵀ) exchanges the roles. Observer design can therefore reuse controller design methods.

## State feedback design via pole placement
The control law u = −Kx gives **ẋ = (A − BK)x**. The closed-loop eigenvalues of (A − BK) are placed to meet specifications (damping, speed). If the system is controllable, K can place poles anywhere. Methods include direct matching of characteristic polynomials for low order and Ackermann's formula:
**K = [0 ... 0 1] Qc⁻¹ φd(A)**,
where φd is the desired characteristic polynomial evaluated at A. Practical limits are actuator saturation and state availability.

## Observers for LTI systems
When states are not measured, build an **observer**:
**x̂̇ = Ax̂ + Bu + L(y − ŷ)**, ŷ = Cx̂.
The error dynamics are ė = (A − LC)e; L is chosen so the eigenvalues of (A − LC) are faster than the closed-loop ones.
Types: **full-order** (estimates all states) and **reduced-order** (estimates only the unmeasured states). Design by duality: design K for (Aᵀ, Cᵀ), then L = Kᵀ.
The **separation principle** lets controller and observer poles be designed independently; the combined eigenvalues are the union of both sets.

**Exam tip:** Show the rank test before attempting pole placement - if the system is not controllable, no K exists.

## Quick self-check
1. Controllability matrix? - Qc = [B AB ... A^{n−1}B].
2. What does the PBH test check? - Rank of [λI − A B] at each eigenvalue.
3. Full-order observer error dynamics? - ė = (A − LC)e.
