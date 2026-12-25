# Computational Fundamentals for Machine Learning (CST294) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module combines two pillars of machine learning mathematics: linear algebra (matrices, systems of equations, vector spaces, linear mappings) and optimization (gradient descent variants, constrained optimization with Lagrange multipliers, convex optimization, linear and quadratic programming).

## Systems of linear equations
- A linear system Ax = b can be solved by Gaussian elimination with partial pivoting, reducing A to row echelon form and then back-substituting; O(n³) for an n×n dense matrix.
- Existence and uniqueness: a solution exists iff rank(A) = rank([A|b]); it is unique iff rank(A) = n (full column rank), otherwise there is a family of solutions.
- Special cases: square invertible systems x = A^{-1}b (solve, never compute A^{-1}); overdetermined systems use least squares; underdetermined systems have infinitely many solutions.
- Geometric view: each equation is a hyperplane; the solution is their intersection.

## Vector spaces
- A vector space over R is closed under addition and scalar multiplication, with distributivity, associativity, identity and inverses.
- **Linear independence:** vectors v1, ..., vk are independent if Σ c_i v_i = 0 implies all c_i = 0; otherwise dependent.
- A **basis** is a maximal independent set (or minimal spanning set); every vector has a unique coordinate representation.
- The **rank** of a matrix is the dimension of its column space = row space = number of pivots; rank(A) = rank(Aᵀ) ≤ min(m, n).
- The **dimension** of a space is the size of any basis; subspaces satisfy dim(U) + dim(W) = dim(U + W) + dim(U ∩ W).

## Linear mappings
- T : V → W is linear if T(αu + βv) = αT(u) + βT(v); it is determined by its action on a basis.
- **Matrix representation:** with ordered bases, T corresponds to a matrix A where the j-th column is T(b_j) expressed in the target basis.
- **Basis change:** if P is the change-of-basis matrix, the representation becomes P^{-1}AP - similar matrices represent the same map.
- **Image and kernel:** Im(T) = {T(v)} and Ker(T) = {v | T(v) = 0}; dim Ker + dim Im = dim V (rank-nullity). T is injective iff Ker = {0}.

## Optimization
- **Gradient descent:** θ ← θ - η∇f(θ), with learning rate η; converges for suitable η on smooth convex functions.
- **Momentum** accumulates velocity v ← βv - η∇f, θ ← θ + v, damping oscillations and accelerating in flat directions.
- **Stochastic gradient descent (SGD):** uses a mini-batch estimate of the gradient, cheaper per step and able to escape shallow noise; variance decreases with batch size.
- **Constrained optimization and Lagrange multipliers:** for min f(x) subject to g(x) = 0, solve ∇f = λ∇g together with g = 0; the Lagrangian is L(x, λ) = f(x) + λg(x).
- **Convex optimization:** f convex (f(θx + (1-θ)y) ≤ θf(x) + (1-θ)f(y)) over a convex set - any local minimum is global.
- **Linear programming:** optimize a linear objective over linear constraints (standard form max cᵀx, Ax ≤ b, x ≥ 0); solved by the simplex method or interior-point methods.
- **Quadratic programming:** minimize ½xᵀQx + cᵀx over linear constraints, with Q positive semidefinite for convexity; important for SVMs and portfolio problems.

**Exam tip:** Always state whether a problem is convex (check Q ≽ 0 or the Hessian) before claiming a gradient method finds the global optimum.

## Quick self-check
1. What does rank(A) = min(m, n) imply for Ax = b? Full row or column rank; solutions exist for every b when rows are independent.
2. What is the effect of momentum? It smooths and accelerates descent along consistent gradient directions.
3. When is a QP convex? When Q is positive semidefinite.
