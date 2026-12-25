# SOLID MECHANICS (RAT303) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from simple axial stress to the general state of stress and strain at a point: principal stresses, invariants, Mohr's circle and strain-displacement relations.

## Stress at a point and Cauchy's equation
Using the method of sections, cut through the point. The stress vector \(t\) on a plane with unit normal n satisfies Cauchy's equation (given without derivation):

\[
t=\sigma^Tn,\qquad t_i=\sigma_{ji}n_j
\]

The state of stress at a point is the symmetric 3×3 matrix:

\[
\sigma=\begin{pmatrix}\sigma_x&\tau_{xy}&\tau_{xz}\\ \tau_{yx}&\sigma_y&\tau_{yz}\\ \tau_{zx}&\tau_{zy}&\sigma_z\end{pmatrix}
\]

**Equality of cross shear:** moment equilibrium gives \(\tau_{xy}=\tau_{yx}\), \(\tau_{yz}=\tau_{zy}\), \(\tau_{zx}=\tau_{xz}\), so only six components are independent.

## Principal planes, principal stress and stress invariants
On principal planes the shear stress is zero and the normal stress is stationary:

\[
\det(\sigma-\lambda I)=0\ \Rightarrow\ \lambda^3-I_1\lambda^2+I_2\lambda-I_3=0
\]

with invariants

- \(I_1=\sigma_x+\sigma_y+\sigma_z\)
- \(I_2=\sigma_x\sigma_y+\sigma_y\sigma_z+\sigma_z\sigma_x-\tau_{xy}^2-\tau_{yz}^2-\tau_{zx}^2\)
- \(I_3=\det(\sigma)\)

The roots are the principal stresses \(\sigma_1\ge\sigma_2\ge\sigma_3\). Maximum shear stress: \(\tau_{max}=(\sigma_1-\sigma_3)/2\).

For plane stress:

\[
\sigma_{1,2}=\frac{\sigma_x+\sigma_y}{2}\pm\sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2+\tau_{xy}^2},\qquad
\tau_{max}=\sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2+\tau_{xy}^2}
\]

## Mohr's circle for 2D
Plot \((\sigma_x,\tau_{xy})\) and \((\sigma_y,-\tau_{xy})\); the circle on this diameter has

- centre \(C=\left(\frac{\sigma_x+\sigma_y}{2},0\right)\)
- radius \(R=\sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2+\tau_{xy}^2}\)

The principal stresses are the circle's intersections with the σ-axis and the maximum shear stress is R. A physical rotation θ corresponds to 2θ on the circle; the pole method gives stresses on any inclined plane.

**Exam tip:** Given σx, σy and τxy, drawing Mohr's circle and reading off principal stresses and maximum shear is a standard exam item.

## Strain at a point and strain-displacement relations
With displacements u, v, w and the displacement gradient \(\partial u_i/\partial x_j\), the small-strain relations are:

\[
\epsilon_x=\frac{\partial u}{\partial x},\quad
\epsilon_y=\frac{\partial v}{\partial y},\quad
\epsilon_z=\frac{\partial w}{\partial z}
\]

\[
\gamma_{xy}=\frac{\partial u}{\partial y}+\frac{\partial v}{\partial x},\quad
\gamma_{yz}=\frac{\partial v}{\partial z}+\frac{\partial w}{\partial y},\quad
\gamma_{zx}=\frac{\partial w}{\partial x}+\frac{\partial u}{\partial z}
\]

The Cartesian strain matrix is

\[
\begin{pmatrix}\epsilon_x&\gamma_{xy}/2&\gamma_{xz}/2\\ \gamma_{xy}/2&\epsilon_y&\gamma_{yz}/2\\ \gamma_{xz}/2&\gamma_{yz}/2&\epsilon_z\end{pmatrix}
\]

For simple problems, differentiate the given displacement field and assemble the matrix.

## Quick self-check
1. Maximum shear stress in 3D? → \((\sigma_1-\sigma_3)/2\).
2. Radius of Mohr's circle? → \(\sqrt{((\sigma_x-\sigma_y)/2)^2+\tau_{xy}^2}\).
3. How many independent stress components exist at a point? → Six.
