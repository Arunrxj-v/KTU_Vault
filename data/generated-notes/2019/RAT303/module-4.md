# SOLID MECHANICS (RAT303) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers column buckling and stability - Euler and Rankine formulas - and the classical theories of failure used in engineering design.

## Fundamentals of buckling and stability
A column under axial compression may fail by **buckling** (loss of stability) rather than by yielding or crushing. The **critical load** \(P_{cr}\) is the axial load at which the straight equilibrium becomes unstable.

- Long, slender members buckle elastically (Euler theory).
- Short members fail by crushing or yielding (Rankine combines both regimes).

## Euler's buckling theory for long columns
For a column with pinned ends and length L:

\[
P_{cr}=\frac{\pi^2EI}{L^2}
\]

In general \(P_{cr}=\pi^2EI/(KL)^2\), where the effective-length factor depends on end conditions: pinned-pinned K=1, fixed-free K=2, fixed-fixed K=0.5, fixed-pinned K≈0.7.

Critical stress:

\[
\sigma_{cr}=\frac{P_{cr}}{A}=\frac{\pi^2E}{(L_e/r)^2}
\]

where the slenderness ratio is \(\lambda=L_e/r\) and the radius of gyration is \(r=\sqrt{I/A}\). Euler's formula is valid only while \(\sigma_{cr}\) is below the proportional limit - i.e., for long columns.

**Exam tip:** Choosing the wrong effective length K is the most common error.

## Rankine's formula for short columns
\[
P_{cr}=\frac{\sigma_cA}{1+a(L_e/r)^2},\qquad
\frac{1}{P_{cr}}=\frac{1}{P_c}+\frac{1}{P_E}
\]

where \(P_c=\sigma_cA\) is the crushing load, \(P_E\) the Euler load and \(a=\sigma_c/(\pi^2E)\). The formula blends crushing (short columns) and buckling (long columns) and matches experimental results over the whole range.

## Theories of failure
For principal stresses \(\sigma_1\ge\sigma_2\ge\sigma_3\), the equivalent stress for each theory is:

- **Rankine (maximum normal stress):** \(\sigma_{eq}=\sigma_1\) - suited to brittle materials.
- **Guest (maximum shear stress, Tresca):** \(\sigma_{eq}=\sigma_1-\sigma_3\) - ductile materials.
- **Saint-Venant (maximum normal strain):** \(\sigma_{eq}=\sigma_1-\nu(\sigma_2+\sigma_3)\).
- **Hencky-von Mises (maximum distortion energy):** \(\sigma_{eq}=\frac{1}{\sqrt2}\sqrt{(\sigma_1-\sigma_2)^2+(\sigma_2-\sigma_3)^2+(\sigma_3-\sigma_1)^2}\) - best for ductile metals.
- **Haigh (maximum strain energy):** \(\sigma_{eq}=\sqrt{\sigma_1^2+\sigma_2^2+\sigma_3^2-2\nu(\sigma_1\sigma_2+\sigma_2\sigma_3+\sigma_3\sigma_1)}\).

For plane stress (\(\sigma_3=0\)): Tresca gives \(\sigma_1\) when \(\sigma_1,\sigma_2\) have the same sign, otherwise \(\sigma_1-\sigma_2\); von Mises gives \(\sqrt{\sigma_1^2-\sigma_1\sigma_2+\sigma_2^2}\).

**Exam tip:** Match theory to material - brittle → Rankine; ductile → von Mises or Tresca - and check whether the equivalent stress exceeds the yield strength.

## Quick self-check
1. Euler load for a pinned column? → \(\pi^2EI/L^2\).
2. Define slenderness ratio. → Effective length divided by radius of gyration, \(L_e/r\).
3. Von Mises equivalent stress in plane stress? → \(\sqrt{\sigma_1^2-\sigma_1\sigma_2+\sigma_2^2}\).
