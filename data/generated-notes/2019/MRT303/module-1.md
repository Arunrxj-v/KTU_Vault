# LINEAR CONTROL SYSTEMS (MRT303) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the basic components of control systems, distinguishes open-loop from closed-loop operation, and develops the transfer function as the central modelling tool. It then covers block diagram reduction, signal flow graphs with Mason's gain formula, and the mathematical modelling of electrical, translational and rotational mechanical systems, including the force-voltage and force-current analogies.

## Open-loop and closed-loop control systems
A control system is an interconnection of components arranged so that a desired output is achieved.

- **Open-loop system:** the control action is independent of the output; there is no feedback (e.g., a toaster or a timer-driven washing machine).
- **Closed-loop system:** the output is measured, fed back and compared with the reference; the error drives the controller (e.g., a thermostat-controlled heater, a speed governor).
- **Basic components:** reference input, summing junction (comparator), controller, plant/process, feedback path, and disturbance input.

**Exam tip:** Comparison questions are common - closed-loop control is more accurate and less sensitive to parameter variations but can be unstable and is costlier; open-loop control is simple and cheap but cannot correct disturbances.

## Transfer function and block diagram reduction
The transfer function is \(G(s)=C(s)/R(s)\), the ratio of output to input Laplace transforms with zero initial conditions.

Reduction rules:
- Blocks in **cascade** multiply: \(G_1G_2\).
- Blocks in **parallel** add: \(G_1\pm G_2\).
- A **feedback loop** reduces to \(G/(1\pm GH)\) (- for negative feedback, + for positive feedback).
- Shift take-off points and summing points using standard rules so the overall input-output relation is unchanged.

**Exam tip:** In reduction problems, label every node, merge cascade/parallel blocks first, then eliminate inner loops before outer loops.

## Signal flow graph and Mason's gain formula
A signal flow graph represents variables as nodes and transfer functions as directed branches.

\[T=\frac{1}{\Delta}\sum_k P_k\Delta_k\]

where \(P_k\) is the gain of the k-th forward path, \(\Delta = 1-\sum L_i+\sum L_iL_j-\dots\) is the determinant (individual loops, non-touching loop pairs, triples...), and \(\Delta_k\) is the determinant of the portion not touching path k.

**Exam tip:** Mason's formula is usually faster than block reduction in exams - list nodes, forward paths and all loops before substituting.

## Modelling of mechanical systems
For mass, spring and dashpot elements write the force balance:
- Mass: \(F=m\ddot{x}\)
- Spring: \(F=kx\)
- Dashpot: \(F=b\dot{x}\)

With zero initial conditions: \(ms^2X(s)+bsX(s)+kX(s)=F(s)\), so \(X(s)/F(s)=1/(ms^2+bs+k)\). Rotational systems are analogous: \(J\ddot{\theta}+B\dot{\theta}+K\theta=T\).

## Electrical systems and analogous systems
For a series RLC circuit, \(L\frac{di}{dt}+Ri+\frac{1}{C}\int i\,dt=v(t)\), giving \(I(s)/V(s)=\frac{s/L}{s^2+(R/L)s+1/(LC)}\).

- **Force-voltage analogy:** force ↔ voltage, velocity ↔ current, mass ↔ inductance, dashpot ↔ resistance, spring ↔ elastance (1/C).
- **Force-current analogy:** force ↔ current, velocity ↔ voltage, mass ↔ capacitance, dashpot ↔ conductance, spring ↔ inverse inductance.
- **Torque-voltage and torque-current analogies** are identical with torque replacing force.

## Quick self-check
1. Reduce a negative feedback loop with forward gain G and feedback H. → \(G/(1+GH)\).
2. What is \(\Delta\) in Mason's gain formula? → \(1-\) (sum of loop gains) \(+\) (products of non-touching loop pairs) \(-\dots\)
3. In the force-voltage analogy, what corresponds to mass? → Inductance.
