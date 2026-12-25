# Mechanics Of Solids And Mechanics Of Machines (ME211) - Module 6
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The last module covers balancing of rotating and reciprocating masses and the theory of mechanical vibration - free, damped, torsional and forced - ending with resonance and vibration isolation.

## Balancing
**Definition:** balancing eliminates or reduces the shaking forces and couples from rotating and reciprocating masses.

- **Static balancing:** the centre of gravity lies on the axis of rotation; \(\sum m_i r_i = 0\) (vector sum).
- **Dynamic balancing:** both the resultant force and the resultant couple vanish; requires \(\sum m_i r_i = 0\) and \(\sum m_i r_i l_i = 0\) - usually done in two balancing planes.
- **Revolving masses:** find the mass-radius product needed in a correction plane.
- **Reciprocating masses:** the primary inertia force \(= m\omega^2 r\cos\theta\) can be balanced by a rotating mass; the secondary force \(= (m\omega^2 r/n)\cos2\theta\) is harder to cancel and is often accepted or balanced with a secondary balancer.
- **Balancing machines:** determine the magnitude and angular position of the unbalance of a rotor.

**Exam tip:** a long rotor may be statically balanced but dynamically unbalanced - the couple is the deciding factor.

## Free vibration
**Definition:** free vibration occurs after an initial disturbance with no external periodic force.

For a mass-spring system:

\[
m\ddot{x} + kx = 0
\]

\[
\omega_n = \sqrt{k/m},\qquad f_n = \frac{1}{2\pi}\sqrt{k/m}
\]

The motion is simple harmonic with period \(T = 2\pi\sqrt{m/k}\).

## Damped vibration
Adding a dashpot gives \(m\ddot{x} + c\dot{x} + kx = 0\).

- Damping ratio \(\zeta = c/(2\sqrt{km})\).
- \(\zeta < 1\): underdamped (oscillatory decay); \(\zeta = 1\): critically damped (fastest return without oscillation); \(\zeta > 1\): overdamped.
- Damped frequency \(\omega_d = \omega_n\sqrt{1-\zeta^2}\).
- Logarithmic decrement \(\delta = \ln(x_1/x_2) = 2\pi\zeta/\sqrt{1-\zeta^2}\) measures damping experimentally.
- **Critical speed of a shaft:** the speed at which the shaft's rotational frequency equals its natural lateral frequency; operating near it causes large whirl.

## Torsional vibration
For a shaft with polar moment \(J\) and torsional stiffness \(k_t = GJ/L\):

\[
J\ddot{\theta} + k_t\theta = 0,\qquad \omega_n = \sqrt{k_t/J}
\]

Multiple inertias connected by shafts form a multi-degree-of-freedom system solved by Holzer's method or eigenvalue analysis.

## Forced vibration and isolation
With harmonic forcing \(F_0\sin\omega t\):

\[
m\ddot{x} + c\dot{x} + kx = F_0\sin\omega t
\]

The amplitude ratio (magnification factor) is \(X/(F_0/k) = 1/\sqrt{(1-r^2)^2 + (2\zeta r)^2}\), where \(r = \omega/\omega_n\).

- At resonance (\(r \approx 1\)) the response is large and limited only by damping.
- **Vibration isolation:** for \(r > \sqrt{2}\), the transmitted force is less than the exciting force; transmissibility \(= \sqrt{(1 + (2\zeta r)^2)/((1-r^2)^2 + (2\zeta r)^2)}\).
- **Vibration absorbers** add a tuned secondary mass to suppress a specific frequency.

## Quick self-check
1. *Define static versus dynamic balancing.* Static: centre of mass on the axis. Dynamic: resultant force and couple both zero.
2. *Give the natural frequency of a mass-spring system.* \(\omega_n = \sqrt{k/m}\).
3. *When does vibration isolation work?* When the frequency ratio \(r > \sqrt{2}\), so transmissibility is below one.
