# NETWORK THEORY (ECT205) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Network functions describe a circuit by the ratio of response to excitation in the s-domain, so the whole behaviour is captured by the poles and zeros of that ratio. This module defines driving-point and transfer functions, shows how to compute them for ladder and non-ladder networks, and interprets pole-zero plots in the time, amplitude and phase domains, ending with stability criteria.

## Network Functions of One- and Two-Port Networks
A network function is \(H(s)=\frac{Y(s)}{X(s)}\) with all initial conditions zero. In a one-port network the driving-point impedance is \(Z(s)=V(s)/I(s)\) and the driving-point admittance is \(Y(s)=1/Z(s)\). In a two-port network the transfer functions are voltage gain \(G_v=V_2/V_1\), current gain \(G_i=I_2/I_1\), transimpedance \(V_2/I_1\) and transadmittance \(I_2/V_1\).
- A network function is a rational function with real coefficients.
- Its degree equals the order of the network.

## Computation of Network Functions for Ladder and Non-Ladder Networks
For a ladder network, combine series and shunt elements in s using ordinary impedance rules and then take the ratio. For a non-ladder (bridged) network, write mesh or node equations in s and eliminate all variables except the desired response and the excitation.
**Exam tip:** Check the units of the final ratio - impedance in ohms, gain dimensionless.

## Poles and Zeros - Significance
Write \(H(s)=K\frac{(s-z_1)(s-z_2)\cdots}{(s-p_1)(s-p_2)\cdots}\). Zeros are the roots of the numerator and poles the roots of the denominator.
- Poles determine the natural response: a pole at \(-\sigma+j\omega\) contributes \(e^{-\sigma t}\cos(\omega t+\phi)\).
- Zeros shape the relative amplitudes of those terms and can block a signal at \(s=z_i\).
- The amplitude response is \(|H(j\omega)|=K\frac{\prod|j\omega-z_i|}{\prod|j\omega-p_i|}\); the phase is the sum of zero angles minus the sum of pole angles.

## Properties and Necessary Conditions
For driving-point functions (positive-real functions):
- Poles and zeros lie in the left half-plane or are simple on the \(j\omega\) axis.
- Poles and zeros alternate on the \(j\omega\) axis.
- Residues at poles are real and positive, and the real part on the \(j\omega\) axis is non-negative.
For transfer functions, all poles must lie in the left half-plane for a stable causal network; zeros may lie anywhere, including the right half-plane (non-minimum-phase networks).

## Stability Criteria
A causal linear network is stable when all poles are in the left half-plane. Marginal stability occurs with simple poles on the \(j\omega\) axis; right-half-plane poles give growing responses. The Routh-Hurwitz array checks a polynomial without solving it: the number of sign changes in the first column equals the number of right-half-plane roots.

## Quick self-check
1. What does a pole at the origin contribute to the time response?
   *A constant (step) term.*
2. Give one necessary condition for a driving-point impedance.
   *It must be a positive-real function - no right-half-plane poles and Re \(Z(j\omega)\ge0\).*
3. What does the Routh array count?
   *Right-half-plane roots, from the sign changes in the first column.*
