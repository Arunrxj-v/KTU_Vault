# ADVANCED CONTROL SYSTEMS (MRT395) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module asks whether a system can be driven to any state (controllability) and whether its states can be inferred from outputs (observability), then develops state feedback controller design and observer design.

## Controllability and observability tests
The system is **controllable** if the controllability matrix

\[
Q_c=\begin{pmatrix}B&AB&A^2B&\dots&A^{n-1}B\end{pmatrix}
\]

has rank n (equivalently \(|Q_c|\neq0\)), and **observable** if

\[
Q_o=\begin{pmatrix}C\\CA\\CA^2\\\vdots\\CA^{n-1}\end{pmatrix}
\]

has rank n.

- **Kalman's test:** rank of \(Q_c\) (controllability) or \(Q_o\) (observability).
- **Gilbert's test:** using diagonal/Jordan form - for controllability, every row of B associated with a distinct eigenvalue must be nonzero; for observability, every corresponding column of C must be nonzero.
- **PBH test:** \(\mathrm{rank}[\lambda I-A\ \ B]=n\) for every eigenvalue λ (controllability); \(\mathrm{rank}[(\lambda I-A)^T\ \ C^T]=n\) for observability.

**Exam tip:** For repeated eigenvalues use PBH or Gilbert's test - Kalman's rank test alone can mislead you.

## Duality principle
The pair (A, B) is controllable if and only if \((A^T, B^T)\) is observable. Hence observer design for (A, C) is exactly controller design for the dual system \((A^T, C^T)\) - you may reuse the same pole-placement procedure.

## State feedback controller design
With state feedback \(u=-Kx+r\), the closed loop is \(\dot x=(A-BK)x+Br\). If (A, B) is controllable, K can place the eigenvalues of \(A-BK\) at any desired locations.

- **Direct method:** equate \(|sI-A+BK|\) to the desired characteristic polynomial \((s^2+2\zeta\omega_ns+\omega_n^2\) for a second-order system) and solve for the elements of K.
- **Ackermann's formula:** \(K=[0\ \dots\ 0\ 1]Q_c^{-1}\phi_d(A)\), where \(\phi_d\) is the desired characteristic polynomial.

**Exam tip:** First check controllability - pole placement is possible only for controllable systems.

## State observers
An observer estimates x from u and y.

Types:
- **Full-order observer:** estimates all states.
- **Reduced-order observer:** estimates only the states not directly measurable.
- **Luenberger observer:** the general linear observer structure.

Full-order observer design:

\[
\dot{\hat x}=A\hat x+Bu+L(y-C\hat x)=(A-LC)\hat x+Bu+Ly
\]

The estimation error \(e=x-\hat x\) obeys \(\dot e=(A-LC)e\), so L is chosen so that (A−LC) has fast, well-damped eigenvalues (typically 2-5 times faster than the controller poles). By duality, design L as K for \((A^T, C^T)\).

**Exam tip:** Use the separation principle: design K first, then L independently; the combined system eigenvalues are the union of the two sets.

## Quick self-check
1. Rank condition for controllability? → \(\mathrm{rank}[B\ AB\ \dots\ A^{n-1}B]=n\).
2. What is the dual of observer design? → Pole placement on \((A^T, C^T)\).
3. What matrix governs observer error dynamics? → \(A-LC\).
