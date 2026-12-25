# Soft Computing Techniques (MR402) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Soft computing is a family of computational methods that tolerate imprecision, uncertainty and partial truth in order to achieve tractability, robustness and low cost of solution. This module introduces its main constituents and then develops fuzzy set theory: the vocabulary of membership functions, the principal fuzzy inference models and the defuzzification methods that turn fuzzy output into a crisp value.

## Soft computing and its constituents

Soft computing differs from conventional "hard" computing because it seeks an approximate answer to an imprecise problem instead of an exact answer to a precisely stated one.

- **Fuzzy logic** reasons with graded membership instead of true/false.
- **Artificial neural networks** learn input-output mappings from example data.
- **Evolutionary computation** (genetic algorithms) searches by selection, crossover and mutation.
- **Probabilistic reasoning** handles uncertainty with Bayesian methods.

**Exam tip:** a good opening answer states the guiding principle: exploit tolerance for imprecision, uncertainty and partial truth to achieve tractability, robustness and low solution cost.

## Fuzzy sets and basic terminology

A fuzzy set $A$ on a universe $X$ is defined by a membership function $\mu_A : X \to [0,1]$. For example, on the universe of heights, the fuzzy set "tall" might assign 0.2 to 160 cm, 0.6 to 175 cm and 1.0 to 190 cm.

- **Membership function:** maps each element to its degree of belonging, between 0 and 1.
- **Support:** all elements with $\mu_A(x) > 0$.
- **Core:** all elements with $\mu_A(x) = 1$.
- **Normality:** a fuzzy set is normal if its maximum membership equals 1.
- **Crossover points:** elements where $\mu_A(x) = 0.5$.
- **$\alpha$-cut:** the crisp set of elements with $\mu_A(x) \ge \alpha$.

**Past KTU question:** Define a fuzzy set with an example and explain membership function, support, core, normality and crossover points.

## Membership functions

- **Triangular:** defined by three parameters $(a,b,c)$; rises linearly from $a$ to $b$ and falls to $c$.
- **Trapezoidal:** four parameters $(a,b,c,d)$; flat top between $b$ and $c$: $\mu(x)=\max\left(\min\left(\frac{x-a}{b-a},1,\frac{d-x}{d-c}\right),0\right)$.
- **Gaussian:** $\mu(x)=e^{-\frac{(x-c)^2}{2\sigma^2}}$, smooth and symmetric about centre $c$.
- **Sigmoidal:** $\mu(x)=\frac{1}{1+e^{-a(x-c)}}$, useful for monotonic "low/high" concepts.

**Past KTU question:** Illustrate trapezoidal and Gaussian membership functions with a diagram and write a note on the sigmoidal membership function.

## Fuzzy inference models

- **Mamdani model:** both antecedent and consequent are fuzzy sets; rule output is clipped (min) or scaled, then aggregated with max. It is intuitive but needs defuzzification.
- **Sugeno model:** the consequent is a crisp function of the inputs. A *zero-order* Sugeno model uses a constant singleton, while a *first-order* model uses a linear expression $z = px + qy + r$.
- **Tsukamoto model:** the consequent is a monotonic membership function, so each rule produces a crisp value by inverse evaluation.

The Mamdani model is more interpretable; Sugeno models are computationally efficient and are the basis of ANFIS.

**Past KTU question:** Describe the Mamdani fuzzy model and how it differs from Sugeno and Tsukamoto models. Describe the types of Sugeno models with examples.

## Defuzzification

Defuzzification converts the aggregated fuzzy output into one crisp number.

- **Centroid of area (COA):** $z^* = \frac{\int z\,\mu(z)\,dz}{\int \mu(z)\,dz}$, the centre of mass.
- **Bisector of area (BOA):** the vertical line dividing the area into two equal halves.
- **Mean of maximum (MOM):** midpoint of the maximum-membership region.
- **Largest of maximum (LOM)** and **smallest of maximum (SOM):** the largest or smallest value attaining maximum membership.

**Past KTU question:** Define defuzzification and explain centroid of area and bisector of area. Explain largest of maximum and smallest of maximum with a diagram.

## Quick self-check

1. **What is the difference between a fuzzy set and a crisp set?** A crisp set gives only 0 or 1 membership; a fuzzy set allows any degree in [0, 1].
2. **When is a fuzzy set called normal?** When at least one element has membership exactly 1.
3. **Which inference model uses singleton or linear consequents?** The Sugeno (Takagi-Sugeno) model.
