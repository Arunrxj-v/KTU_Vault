# ADVANCED CONTROL SYSTEMS (MRT395) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Real systems contain nonlinearities such as saturation, dead zone and backlash. This module classifies nonlinear behaviour, introduces phase-plane analysis and the isocline method, and develops Lyapunov stability theory for nonlinear and LTI systems.

## Types and characteristics of nonlinear systems
Common nonlinearities: saturation, dead zone, backlash, relay (on-off), friction, hysteresis.

Characteristics:
- Superposition does not hold.
- The response depends on input amplitude - **jump resonance** is a sudden jump in the amplitude-frequency response.
- **Limit cycles:** sustained self-oscillations of fixed amplitude and period.
- **Frequency entrainment:** the system locks onto a nearby external frequency.

A nonlinear system may have several equilibrium points and may be stable in one region and unstable in another.

## Phase plots: concepts and singular points
For \(\dot x_1=x_2\), \(\dot x_2=f(x_1,x_2)\), trajectories are plotted in the phase plane. **Singular points** (equilibria) satisfy \(\dot x_1=\dot x_2=0\). They are classified by the eigenvalues of the Jacobian:

- **Node** (stable/unstable): real eigenvalues of the same sign.
- **Saddle:** real eigenvalues of opposite signs.
- **Focus** (stable/unstable): complex conjugate eigenvalues.
- **Centre:** purely imaginary eigenvalues.

**Stability definitions:** an equilibrium is stable if nearby trajectories stay nearby, asymptotically stable if they also converge to it, and unstable if they diverge.

## Construction of phase trajectories: isocline method
An isocline is the locus where \(dx_2/dx_1=c\) (constant slope). Draw several isoclines with short slope markers and sketch trajectories following the markers from given initial conditions. The method works for linear and nonlinear systems; for nonlinear systems the isoclines are usually curves.

## Lyapunov stability analysis
A function V(x) with \(V(0)=0\) and \(V(x)>0\) for \(x\neq0\) (positive definite) is a **Lyapunov function** if its derivative along trajectories, \(\dot V(x)=\nabla V\cdot f(x)\), satisfies:

- \(\dot V\le0\): stable (Lyapunov stability).
- \(\dot V<0\): asymptotically stable.
- \(\dot V>0\): unstable.

For LTI \(\dot x=Ax\), choose \(V=x^TPx\) with \(P>0\). Then \(\dot V=x^T(A^TP+PA)x\), and asymptotic stability requires

\[
A^TP+PA=-Q,\qquad Q>0
\]

(the Lyapunov equation). If a positive definite P exists for some positive definite Q, then A is Hurwitz.

**Exam tip:** For linear systems, solve the Lyapunov equation with Q=I; for nonlinear systems, try a candidate such as \(V=x_1^2+x_2^2\) and check the sign of \(\dot V\).

## Quick self-check
1. What is a limit cycle? → An isolated sustained oscillation of fixed amplitude and period.
2. A singular point with complex eigenvalues having positive real parts? → Unstable focus.
3. Lyapunov condition for asymptotic stability? → V positive definite and V-dot negative definite.
