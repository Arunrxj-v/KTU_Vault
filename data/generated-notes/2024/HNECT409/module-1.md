# Linear Algebra For Communication (HNECT409) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Communication systems manipulate signals, and every signal can be treated as a vector in a linear space. This module develops vector spaces, inner products, bases and projections, the vocabulary behind modulation, filtering and detection.

## Vector Spaces and Subspaces
A vector space over the real or complex numbers is a set closed under addition and scalar multiplication satisfying the usual axioms.
- To test whether a subset is a subspace, check that it contains the zero vector and is closed under addition and scalar multiplication.
- The span of a set is all its linear combinations; a linearly independent spanning set is a basis and its size is the dimension.
- Examples include R^n, C^n, polynomials of bounded degree and band-limited signals of finite duration.
- Signal energy and duration correspond to geometric notions in these spaces.
**Exam tip:** Show closure in two lines rather than verifying all eight axioms; the subspace test is sufficient.

## Inner Products and Norms
The inner product measures angle and similarity: for vectors it is the sum of products (with conjugation in the complex case), and for signals an integral.
- The induced norm is ||x|| = sqrt(<x, x>); for signals its square is the energy.
- Cauchy-Schwarz: |<x, y>| <= ||x|| ||y||, with equality iff x and y are linearly dependent.
- Orthogonality means zero correlation, the basis of orthogonal modulation and multiple access.
- Squared distance ||x - y||^2 is the natural error metric in detection.
**Example:** cos(2 pi t) and sin(2 pi t) are orthogonal over one period, each with energy 1/2.
**Exam tip:** In complex spaces use the conjugate in the second argument and keep the order consistent.

## Bases and Signal Representation
An orthogonal basis represents any signal as x = sum c_i phi_i with coefficients c_i = <x, phi_i> / ||phi_i||^2.
- For an orthonormal basis c_i = <x, phi_i> and no matrix inversion is needed.
- Parseval's identity: the energy of x equals the sum of |c_i|^2 ||phi_i||^2.
- The Fourier series is exactly such an expansion using complex exponentials.
- Changing bases is a linear transformation, often implemented by the FFT for the Fourier basis.
**Exam tip:** Verify the basis is orthogonal before using the simple coefficient formula.

## Projections and Approximation
Projecting onto a subspace gives the best approximation: P x = Phi (Phi^H Phi)^-1 Phi^H x for columns Phi.
- The residual x - P x is orthogonal to the subspace (the normal equations).
- Gram-Schmidt orthogonalises a basis step by step and produces the QR factorisation.
- In receivers, projecting onto the signal subspace separates the transmitted component from orthogonal noise.
- With an orthonormal basis the projection simplifies to P = Phi Phi^H and is numerically stable.
**Exam tip:** Remember the geometric characterisation (best approximation means orthogonal residual) and many proofs become trivial.

## Quick self-check
1. **What are the two conditions of the subspace test?** Contains zero and closed under addition and scalar multiplication.
2. **State Parseval's identity.** The signal energy equals the sum of squared coefficient magnitudes times basis norms.
3. **How is the projection coefficient computed for an orthonormal basis?** c_i = <x, phi_i>.
