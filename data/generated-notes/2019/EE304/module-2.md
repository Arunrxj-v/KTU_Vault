# Advanced Control Theory (EE304) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers state-feedback design via pole placement, controllability and observability, and sampled-data control systems: pulse transfer functions, stability tests (Routh–Hurwitz after bilinear transformation, and Jury's test), and state-space representation of sampled systems.

## State-space model and state feedback
- Continuous system: ẋ = A x + B u, y = C x + D u.
- State feedback: u = −K x + r; the closed loop is ẋ = (A − B K)x + B r, and the eigenvalues of A − B K are the closed-loop poles.
- Pole placement: if (A,B) is controllable, K can place all n poles arbitrarily (for a single-input system, by coefficient matching or Ackermann's formula).

## Controllability and observability
- **Controllability:** the system can be driven from any state to any state in finite time; the controllability matrix P_c = [B AB A²B ... A^(n−1)B] has rank n.
- **Observability:** the initial state can be determined from output measurements; the observability matrix O = [C; CA; ...; CA^(n−1)] has rank n.
- **Duality:** (A,B) is controllable iff (A^T, B^T) is observable.
- Controllability determines whether pole placement is possible; observability determines whether a state observer can be built.
- **Ackermann's formula:** K = [0 ... 0 1]·P_c^(−1)·φ(A), where φ is the desired characteristic polynomial evaluated at A.

**Exam tip:** For a numerical, form P_c, check its determinant or rank, and only then apply Ackermann.

## Sampled-data systems
- A continuous plant with a zero-order hold and a sampler gives the pulse transfer function G(z) = Z{G(s)/s}, and the closed loop C(z)/R(z) = G(z)/(1 + G(z)H(z)).
- The sampling period T affects stability and performance; too large a T loses information and can destabilise.
- A sampled-data system is stable when the roots of the characteristic equation lie inside the unit circle |z| < 1.
- The primary strip of the s-plane maps to the unit disc; the left half of the s-plane maps inside |z| = 1.

## Stability tests
- **Routh–Hurwitz criterion:** apply it after the bilinear transformation z = (1 + w)/(1 − w) (or w = (z − 1)/(z + 1)); the characteristic polynomial in w is then tested for the left half-plane.
- **Jury's test:** for F(z) = a_n z^n + ... + a_0, a necessary condition is F(1) > 0 and (−1)^n·F(−1) > 0; then check |a_0| < a_n and build the Jury array. All roots lie inside the unit circle if the array conditions hold.
- Jury's test is the discrete analogue of Routh–Hurwitz and needs no transformation.

## State-space representation of sampled systems
- Discrete state equations: x(k+1) = Φ x(k) + Γ u(k), y(k) = C x(k) + D u(k), with Φ = e^(AT) and Γ = ∫_0^T e^(Aτ)·B dτ.
- The z-transform gives X(z) = (zI − Φ)^(−1)·z·x(0) + ...; the characteristic polynomial is det(zI − Φ) = 0.
- Controllability and observability are defined analogously with [Γ ΦΓ ...] and [C; CΦ; ...].

## Quick self-check
1. State the controllability matrix. — P_c = [B AB ... A^(n−1)B].
2. Where must the roots of a stable sampled system lie? — Inside the unit circle.
3. What is the bilinear transform used for? — To convert a z-domain stability problem into a w-domain Routh–Hurwitz problem.
