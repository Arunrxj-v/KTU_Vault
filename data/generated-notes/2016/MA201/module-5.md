# Linear Algebra and Complex Analysis (MA201) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module moves to linear algebra: solving systems of linear equations by Gauss elimination, understanding coefficient and augmented matrices, row echelon form, rank, and the structure of solutions of homogeneous and non-homogeneous systems.

## Linear systems, coefficient matrix and augmented matrix

A system of \(m\) equations in \(n\) unknowns is written \(Ax = b\).

- \(A\) is the \(m\times n\) **coefficient matrix**; \([A|b]\) is the **augmented matrix**.
- The system is consistent if it has at least one solution.
- Linear systems model networks, equilibrium problems and many engineering computations.

## Gauss elimination and back substitution

Reduce \([A|b]\) to row echelon form using elementary row operations:

1. Use the first equation to eliminate \(x_1\) from the others.
2. Continue with the remaining submatrix.
3. Solve from the bottom up by **back substitution**.

- Elementary row operations: interchange rows, multiply a row by a nonzero scalar, add a multiple of one row to another.
- These operations preserve the solution set: the new system is **row equivalent**.

## Gauss elimination: three possible cases

After elimination:

- **Unique solution:** \(n\) pivots, no contradictory row.
- **Infinitely many solutions:** fewer pivots than unknowns, free variables remain.
- **No solution:** a row \([0\ 0\ \dots\ |\ c]\) with \(c\neq0\), e.g. \(0 = c\).

**Exam tip:** Always state which of the three cases applies and give the rank of \(A\) and of \([A|b]\); the comparison \(r(A)\) vs \(r([A|b])\) decides consistency.

## Row echelon form and information from it

A matrix is in row echelon form if the leading entry of each row is to the right of the leading entry of the row above, and zero rows are at the bottom.

- Number of nonzero rows = rank.
- Columns containing pivots are **basic variables**; the rest are **free variables**.
- The information from it includes consistency, number of solutions and a parametric description of the solution set.

## Linear independence, rank and vector spaces

- Vectors \(v_1,\dots,v_k\) are **linearly independent** if \(\sum c_i v_i = 0\) implies all \(c_i=0\).
- The **rank** of a matrix is the number of linearly independent rows (or columns); it equals the number of pivots.
- A **vector space** is closed under addition and scalar multiplication; a **basis** is a linearly independent spanning set, and its size is the **dimension**.
- \(\mathbb{R}^3\) has dimension 3, with basis \(e_1, e_2, e_3\).

## Solution of linear systems and fundamental theorem

For \(Ax=b\):

- \(r(A) < r([A|b])\): no solution.
- \(r(A) = r([A|b]) = n\): unique solution.
- \(r(A) = r([A|b]) = r < n\): infinitely many solutions with \(n-r\) free parameters.

The general solution is \(x = x_p + x_h\), where \(x_p\) is one particular solution and \(x_h\) any solution of \(Ax=0\). This is the fundamental theorem of non-homogeneous systems (statement, without proof).

**Exam tip:** The number of free variables is \(n - r(A)\); use it to check your parametric solution.

## Homogeneous linear systems

For \(Ax=0\) the system is always consistent (trivial solution \(x=0\)).

- Non-trivial solutions exist iff \(r(A)<n\).
- The solution set is a subspace of dimension \(n-r(A)\).
- For a square matrix, non-trivial solutions exist iff \(\det A = 0\).

## Quick self-check

1. **How do you decide consistency from rank?** Compare rank of \(A\) with rank of \([A|b]\): equal means consistent.
2. **What are free variables?** Non-pivot variables that can be assigned arbitrary parameters in the solution.
3. **When does \(Ax=0\) have non-trivial solutions?** When the rank is less than the number of unknowns.
