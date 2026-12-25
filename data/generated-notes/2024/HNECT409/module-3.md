# Linear Algebra For Communication (HNECT409) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Eigenvalues and singular values expose the intrinsic directions of a linear system. In communications they describe channel modes, filter poles and covariance structure.

## Eigenvalues and Diagonalisation
For a square matrix A an eigenvector satisfies A v = lambda v; eigenvalues solve det(A - lambda I) = 0.
- The trace equals the sum of the eigenvalues and the determinant equals their product.
- A is diagonalisable iff it has n independent eigenvectors: A = V Lambda V^-1.
- Hermitian matrices have real eigenvalues and orthogonal eigenvectors (the spectral theorem).
- For a 2 x 2 matrix, lambda = (tr +/- sqrt(tr^2 - 4 det)) / 2.
**Exam tip:** State the diagonalisability condition; distinct eigenvalues are sufficient but not necessary.

## Positive Definite Matrices and Quadratic Forms
A Hermitian matrix A is positive definite if x^H A x > 0 for every nonzero x.
- Equivalent conditions: all eigenvalues positive, all leading principal minors positive, or A = B^H B with B of full column rank.
- Covariance and Gram matrices are always positive semidefinite.
- The Cholesky factor performs whitening in estimation problems.
- Quadratic forms appear as output energy, filter metrics and beamformer gain.
**Exam tip:** Use Sylvester's criterion for small matrices and eigenvalues when the matrix is already factored.

## Singular Value Decomposition
Any m x n matrix factors as A = U Sigma V^H with unitary U and V and non-negative diagonal Sigma.
- Singular values are sqrt of the eigenvalues of A^H A; rank is the number of nonzero ones.
- Left singular vectors span the column space and right singular vectors the row space.
- The best rank-k approximation in the Frobenius norm comes from truncating Sigma (Eckart-Young).
- The 2-norm condition number is the ratio of extreme singular values.
**Exam tip:** The SVD exists for any matrix, whereas eigendecomposition needs a square, diagonalisable one.

## Channel Applications: MIMO
A narrowband MIMO channel y = H x + n is decomposed as H = U Sigma V^H.
- Transmitting along V and receiving along U creates parallel subchannels with gains sigma_i.
- Water-filling allocates power across subchannels according to gain and noise level.
- Capacity is the sum of log2(1 + P_i sigma_i^2 / noise) maximised over the power allocation.
- Rank deficiency means some modes carry no signal and should not be excited.
**Exam tip:** Draw the U-Sigma-V block diagram and assign each block correctly to precoder or combiner.

## Quick self-check
1. **What does a Hermitian matrix guarantee?** Real eigenvalues and orthogonal eigenvectors.
2. **How is the MIMO channel turned into parallel subchannels?** By the SVD, sending along V and receiving along U.
3. **When is a matrix positive definite by minors?** When all leading principal minors are positive.
