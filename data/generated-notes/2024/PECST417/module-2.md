# Soft Computing (PECST417) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Fuzzy logic generalizes classical sets so that an element can belong to a set to a degree between 0 and 1. This module develops fuzzy sets, membership functions and their operations, linguistic variables and hedges, fuzzy relations and if-then rules, and the fuzzification/defuzzification pipeline that turns fuzzy inputs into a crisp control output. Mamdani and Sugeno are the two standard inference mechanisms.

## Fuzzy sets and their properties
A fuzzy set $A$ on universe $X$ is a set of pairs $(x,\mu_A(x))$ with membership $\mu_A:X\to[0,1]$ (classical sets allow only $\{0,1\}$).

Key properties:
- **Support** - $\{x:\mu_A(x)>0\}$; **core** - $\{x:\mu_A(x)=1\}$.
- **Height** - $\sup_x \mu_A(x)$; **normal** if the height is 1, otherwise subnormal.
- **Convexity** - for all $x_1,x_2$ and $\lambda\in[0,1]$, $\mu_A(\lambda x_1+(1-\lambda)x_2)\ge\min(\mu_A(x_1),\mu_A(x_2))$.
- **$\alpha$-cut** - the crisp set $A_\alpha=\{x:\mu_A(x)\ge\alpha\}$.
- **Cardinality/fuzzy cardinality** - often the sum of memberships for discrete universes.

## Membership functions
A membership function maps a value to its degree of belonging. Common shapes: triangular, trapezoidal, Gaussian, sigmoid, singleton. Features to know: support, boundary, kernel (core), height, and whether it is continuous, normal, or convex.

**Exam tip:** Sketching the triangle $(a,b,c)$ - zero at $a$, one at $b$, zero at $c$ - is often enough for a full-mark diagram.

## Operations on fuzzy sets
For all $x$, with standard (Zadeh) operators:
- Union: $\mu_{A\cup B}=\max(\mu_A,\mu_B)$.
- Intersection: $\mu_{A\cap B}=\min(\mu_A,\mu_B)$.
- Complement: $\mu_{\bar A}=1-\mu_A$.

Other t-norms/t-conorms exist (algebraic product, bounded sum). De Morgan's laws hold for the standard pair.

## Linguistic variables and hedges
A linguistic variable such as *temperature* takes words (*cold*, *warm*, *hot*) as values, each backed by a fuzzy set. **Hedges** modify their meaning: *very* (concentration, often $\mu^2$), *somewhat* ($\sqrt{\mu}$), *not* ($1-\mu$), *more or less*.

## Fuzzy relations and if-then rules
A fuzzy relation on $X\times Y$ is a membership $\mu_R(x,y)$. A fuzzy if-then rule "IF $x$ is A THEN $y$ is B" is a fuzzy relation computed as a t-norm (commonly min): $\mu_{R}(x,y)=\min(\mu_A(x),\mu_B(y))$. Rule composition uses max-min (or max-product) inference.

## Fuzzification and defuzzification
**Fuzzification** maps crisp inputs to membership degrees using the defined functions.

**Defuzzification** converts the aggregated fuzzy output back to a crisp value. Common methods:
- **Centroid (center of area):** $z^*=\frac{\sum \mu(z)\,z}{\sum \mu(z)}$ - smooth, widely used.
- **Weighted average** - for singleton/Sugeno outputs.
- **Max-membership (height)** - take the peak.
- **Mean-max** - average the peaks.

**$\lambda$-cuts** decompose a fuzzy set into crisp sets $A_\lambda$; the output can be assembled from the centroids of successive cuts (weighted by cut level). They are useful for analysis and for the "resolution identity" representation of a fuzzy set.

## Fuzzy inference: Mamdani vs Sugeno
Both follow: fuzzify inputs -> evaluate rule antecedents -> aggregate -> defuzzify.
- **Mamdani:** both antecedent and consequent are fuzzy sets; aggregation of clipped fuzzy output shapes, then centroid. More intuitive but computationally heavier.
- **Sugeno (Takagi-Sugeno):** the consequent is a function of the inputs (often a constant or linear expression), so output is a weighted average of rule outputs. Faster and better suited to optimization and control.

**Exam tip:** For a two-rule example, compute firing strengths with min, aggregate with max, and take the centroid - show the working.

## Quick self-check
1. What is the $\alpha$-cut of a fuzzy set at $\alpha=0.5$?
   - The crisp set of elements with membership at least 0.5.
2. Which defuzzification method is most common for Mamdani systems?
   - The centroid (center of area) method.
3. What is the main structural difference between Mamdani and Sugeno?
   - Mamdani consequents are fuzzy sets; Sugeno consequents are functions (constants or linear expressions).
