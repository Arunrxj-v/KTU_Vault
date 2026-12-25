# LINEAR CONTROL SYSTEMS (EET302) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces control systems and their mathematical representation. It covers open-loop and closed-loop configurations, transfer-function modelling of electrical and mechanical systems, block-diagram reduction and Mason's gain formula. These representations are the basis for all analysis in later modules.

## Open-Loop and Closed-Loop Control Systems
- Open-loop system: the output is not fed back, so control depends only on the input (e.g. a timed washing machine).
- Closed-loop system: the output is measured and fed back, compared with the reference, and the error drives the plant.
- Feedback improves accuracy, reduces sensitivity to parameter variations and rejects disturbances, but can cause instability.
- An automatic control system performs the control action without a human operator.

**Exam tip:** Compare the two configurations on accuracy, stability and sensitivity.

## Necessity and Significance of Automatic Control
- Automates industrial processes and achieves precision beyond human capability.
- Allows operation in inaccessible or hazardous environments.
- Improves speed, accuracy and safety, and reduces operator effort.
- Applications: robotics, process control, aerospace, power systems and biomedical devices.

## Modelling of LTI Systems: Transfer Function Representation
- A linear time-invariant (LTI) system obeys superposition and time invariance.
- Transfer function G(s) = C(s)/R(s): the Laplace transform of the output over that of the input, with zero initial conditions.
- It is a ratio of polynomials in s; the roots of the denominator are poles and those of the numerator are zeros.
- Poles determine the natural response; zeros shape the forced response.

## Electrical System Modelling
- Apply KVL/KCL in the s-domain using impedances R, sL and 1/(sC).
- Example (series RLC, input vi, output vc): L di/dt + Ri + vc = vi, i = C dvc/dt, giving Vc(s)/Vi(s) = 1/(LCs² + RCs + 1).
- Transfer functions follow directly from the s-domain circuit.
- State variables (inductor current, capacitor voltage) give equivalent first-order models.

## Translational and Rotational Mechanical Systems
- Translational elements: mass m (force–acceleration), spring k (force–displacement), dashpot b (force–velocity): m d²x/dt² + b dx/dt + kx = F.
- Rotational elements: moment of inertia J, torsional spring k, viscous friction b: J d²θ/dt² + b dθ/dt + kθ = T.
- Mechanical impedances are analogous to electrical ones (force ↔ current, velocity ↔ voltage analogy).
- Gravity or external loads add constant terms to the force/torque equation.

**Exam tip:** Draw the free-body diagram before writing the differential equation.

## DC Servomotor Modelling
- Armature circuit: Va = Ra ia + La dia/dt + Eb, with back emf Eb = Kbω.
- Torque: Tm = Kt ia, and J dω/dt + Bω = Tm − TL.
- Combining gives ω(s)/Va(s) = Kt/[(Las + Ra)(Js + B) + KbKt].
- Neglecting La gives a second-order system; the back-emf term provides damping.

## Block Diagram Representation and Reduction
- Blocks represent transfer functions; summing junctions add signals; take-off points duplicate signals.
- Reduction rules: series blocks multiply, parallel blocks add, and a feedback loop reduces to G/(1 ± GH).
- Moving a take-off point or summing point across a block requires compensating factors (e.g. 1/G).
- Repeated application reduces a complex diagram to a single transfer function.

**Exam tip:** Show intermediate reduced diagrams; marks are awarded for correct steps.

## Signal Flow Graph and Mason's Gain Formula
- A signal flow graph represents variables as nodes and transfer functions as directed branches.
- Mason's gain formula: T = (1/Δ) Σ PkΔk, where Pk is the gain of the k-th forward path.
- Δ = 1 − ΣLi + ΣLiLj − ... includes individual loop gains, products of non-touching loops with alternating signs.
- Δk is Δ evaluated after removing loops touching path k.

**Exam tip:** Identify all individual loops and non-touching loop pairs before substituting.

## Quick self-check
1. Define a transfer function. → The ratio of the Laplace transforms of output and input with zero initial conditions.
2. Give Mason's gain formula. → T = (1/Δ)ΣPkΔk.
3. Transfer function of a series RLC circuit with output across C? → 1/(LCs² + RCs + 1).
