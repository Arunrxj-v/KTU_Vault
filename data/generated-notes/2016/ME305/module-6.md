# Computer Programming & Numerical Methods (ME305) - Module 6
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The last module applies numerical methods to data fitting and partial differential equations: least-squares curve fitting, correlation, classification of PDEs, and finite-difference solution of Laplace's equation, with program preparation.

## Curve fitting
**Definition:** curve fitting finds a mathematical function that best represents a set of scattered data.

**Method of least squares:** choose parameters minimising the sum of squared residuals \(S = \sum (y_i - f(x_i))^2\).

- **Linear fit** \(y = a + bx\):
\[
b = \frac{n\sum x_i y_i - \sum x_i \sum y_i}{n\sum x_i^2 - (\sum x_i)^2},\qquad
a = \frac{\sum y_i - b\sum x_i}{n}
\]
- **Non-linear relationships** are linearised by transformation: \(y = ax^b\) becomes \(\log y = \log a + b\log x\); \(y = ae^{bx}\) becomes \(\ln y = \ln a + bx\) - then apply the linear formulas.

**Exam tip:** plot the transformed data first; a straight line on the log-log plot confirms the power law.

## Linear correlation and measures
**Definition:** correlation measures the strength of linear association between two variables.

- **Correlation coefficient (Pearson):**
\[
r = \frac{n\sum xy - \sum x\sum y}{\sqrt{[n\sum x^2 - (\sum x)^2][n\sum y^2 - (\sum y)^2]}}
\]
- \(r\) lies between -1 and +1: +1 perfect positive, 0 no linear relation, -1 perfect negative.
- **Coefficient of determination** \(r^2\) is the fraction of variance explained by the fit.
- **Spearman rank correlation** applies when data are ranks or non-linear monotonic.

## Partial differential equations
**Definition:** a PDE contains partial derivatives of an unknown function of two or more variables.

**Classification** (for \(A u_{xx} + B u_{xy} + C u_{yy} + \dots = 0\), discriminant \(B^2 - 4AC\)):
- **Elliptic** if \(B^2 - 4AC < 0\) (e.g. Laplace equation \(u_{xx} + u_{yy} = 0\)) - boundary-value problems, steady state.
- **Parabolic** if \(B^2 - 4AC = 0\) (e.g. heat equation \(u_t = \alpha u_{xx}\)) - marching problems.
- **Hyperbolic** if \(B^2 - 4AC > 0\) (e.g. wave equation \(u_{tt} = c^2 u_{xx}\)) - wave problems.

## Laplace equation and finite differences
**Laplace equation:** \(u_{xx} + u_{yy} = 0\) governs steady-state heat conduction, potential flow and electrostatics, solved with boundary conditions (Dirichlet, Neumann or mixed).

**Finite difference method:** replace derivatives by difference approximations on a grid with spacing \(h\):

\[
u_{xx} \approx \frac{u_{i-1,j} - 2u_{i,j} + u_{i+1,j}}{h^2},\qquad
u_{yy} \approx \frac{u_{i,j-1} - 2u_{i,j} + u_{i,j+1}}{h^2}
\]

For a square grid, Laplace's equation gives the average rule:

\[
u_{i,j} = \frac{u_{i-1,j} + u_{i+1,j} + u_{i,j-1} + u_{i,j+1}}{4}
\]

Boundary values are known; interior values are solved iteratively (Gauss-Seidel or Jacobi) until convergence.

**Exam tip:** with a 3x3 interior grid, write five unknowns and five equations, or iterate the average rule starting from an initial guess.

## Numerical problems and programs
- Fit a straight line to experimental data and predict a value.
- Solve a 3x3 linear system by Gauss elimination.
- Solve Laplace's equation on a rectangular grid with given boundary temperatures.

## Quick self-check
1. *State the least-squares principle.* Minimise the sum of squared deviations between the data and the fitted curve.
2. *Classify the heat equation.* Parabolic.
3. *Write the finite-difference form of Laplace's equation on a square grid.* Each interior node is the average of its four neighbours.
