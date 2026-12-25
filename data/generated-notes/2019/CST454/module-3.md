# Fuzzy Set Theory And Applications (CST454) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
A fuzzy relation expresses graded relationships between elements of two universes. This module covers composition, tolerance and equivalence relations, and similarity measures used in clustering and decision making.

## Fuzzy relations and composition
A fuzzy relation R on X × Y has μR(x,y) ∈ [0,1].

- **Max-min composition:** (R ∘ S)(x,z) = max_y min(μR(x,y), μS(y,z)).
- **Max-product composition:** (R · S)(x,z) = max_y [μR(x,y) · μS(y,z)].

**Past KTU question:** Given membership functions for athlete speed categories Low, Medium, High, find R = Low × Medium, S = Medium × High, T = R ∘ S (max-min), and P = R · S (max-product).

Mini-example: with R = [0.5 0.2] and S = [[0.4 0.1],[0.3 0.8]], max-min gives [max(min(0.5,0.4),min(0.2,0.3)), max(min(0.5,0.1),min(0.2,0.8))] = [0.4, 0.2].

## Properties of relations
- **Domain:** {x | ∃y, μR(x,y) > 0}
- **Range:** {y | ∃x, μR(x,y) > 0}
- **Height:** max μR(x,y)
- **Normal:** height = 1; otherwise subnormal
- **λ-cut relation:** R_λ = {(x,y) | μR(x,y) ≥ λ}, a crisp relation

**Past KTU question:** For a fuzzy binary relation representing "x is much smaller than y", find the domain and range, the height, and whether R is normal or subnormal.

## Tolerance and equivalence relations
- Reflexive: μR(x,x) = 1. Symmetric: μR(x,y) = μR(y,x). Max-min transitive: R ∘ R ⊆ R.
- A **tolerance relation** is reflexive and symmetric.
- An **equivalence relation** is a tolerance relation that is also transitive.

Any λ-cut of a fuzzy tolerance relation is a crisp tolerance relation: reflexivity gives (x,x) ∈ R_λ, and symmetry gives (y,x) ∈ R_λ whenever (x,y) ∈ R_λ.

The max-min transitive closure converts a tolerance relation into an equivalence relation by repeatedly computing R ∪ (R ∘ R) until stable.

**Past KTU questions:** Show that a λ-cut relation of a fuzzy tolerance relation results in a crisp tolerance relation. Given a fuzzy relation R, check whether it is a tolerance relation and, if so, find the equivalence relation matrix using max-min transitive closure.

## Similarity relations
A similarity relation can be computed from object-attribute data:

- **Max-min method:** pairwise similarity as max over attributes of min(μᵢ(a), μⱼ(a)).
- **Cosine similarity:** cos θ = (x · y)/(|x| |y|), the normalised dot product.

**Past KTU question:** For three lakes evaluated on poor/fair/good water quality, find the similarity relation using max-min and cosine similarity.

## Quick self-check
1. What defines a tolerance relation? - Reflexivity and symmetry.
2. What is the max-min composition formula? - max over y of min(μR(x,y), μS(y,z)).
3. What does the transitive closure produce? - The smallest transitive superset, turning a tolerance relation into an equivalence relation.
