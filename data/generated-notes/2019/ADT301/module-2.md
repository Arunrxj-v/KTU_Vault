# Foundations Of Data Science (ADT301) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Raw data are rarely ready for analysis: they contain missing values, noise, duplicates and incompatible scales. This module covers data types, data quality, cleaning, integration, binning and normalisation with worked examples.

## Types of data

- **Categorical (qualitative):** labels.
  - *Nominal:* no order - colour, gender, city.
  - *Ordinal:* ordered - grade (A, B, C), satisfaction (low, medium, high).
- **Numerical (quantitative):**
  - *Discrete:* countable - number of children.
  - *Continuous:* measurable - height, temperature, income.
- **Text, image, audio, graph:** unstructured or semi-structured forms.

**Past KTU questions:** Define categorical attributes. What are the different types? Differentiate between classification and regression (the latter is answered in Module 3).

## Data quality and its impact

Data quality problems directly damage mining results: "garbage in, garbage out."

Common issues:

- Incomplete data (missing values).
- Noisy data (errors, outliers, sensor glitches).
- Inconsistent data (e.g. "Kerala" vs "KL", duplicate records).
- Incorrect or outdated values.
- Disproportionate representation (sampling bias).

Their effects: biased models, inflated error, wrong business decisions and lost trust. Preprocessing addresses them through cleaning, integration, reduction and transformation.

**Past KTU question:** Discuss data quality and its impact on data mining results, the types of quality issues and how preprocessing addresses them.

## Data cleaning: missing values

Strategies:

1. Delete the tuple or the attribute if loss is small.
2. Fill with a global constant ("unknown") - simple but distorts distributions.
3. Fill with mean/median/mode - preserves centre but shrinks variance.
4. Predict the missing value with a model (k-NN, regression) using other attributes.
5. Add an indicator for missingness when it may be informative.

The right choice depends on why data are missing and how much is missing.

**Past KTU question:** Describe the process of handling missing values during data cleaning.

## Binning for noisy data

Binning smooths noise by sorting values into bins and replacing each value by a bin statistic.

**Worked example:** annual household income (thousands): 32, 45, 33, 47, 52, 51, 70, 73, 120, 130, 128, 125, 118, 130, 140.

Sorted: 32, 33, 45, 47, 51, 52, 70, 73, 118, 120, 125, 128, 130, 130, 140.

Equal-frequency bins of 5:

- Bin 1: 32, 33, 45, 47, 51 → mean 41.6
- Bin 2: 52, 70, 73, 118, 120 → mean 86.6
- Bin 3: 125, 128, 130, 130, 140 → mean 130.6

**Smoothing by bin mean** replaces every value with its bin mean; **smoothing by bin boundary** replaces each value with the nearest boundary (e.g. bin 1 → 32 or 51); **smoothing by median** uses the bin median. Binning reduces noise but can destroy real detail, so bin width must be chosen carefully.

**Past KTU question:** Given a dataset of annual household income, use binning methods to smooth the data and illustrate the steps.

## Data integration

Data integration combines data from multiple sources into a coherent store: databases, flat files, web APIs and sensor streams. It matters because related data usually live in separate systems (CRM, ERP, warehouse).

Process: schema matching (identify equivalent attributes), entity identification (same real-world entity across sources), conflict resolution (units, naming), and redundancy removal (correlation analysis or chi-square).

Challenges: differing schemas and semantics, duplicate records, inconsistent units, missing keys, data privacy across systems and update timing.

**Past KTU question:** What is data integration and why is it crucial in data preprocessing? Explain how it is performed and the challenges that can arise.

## Normalisation

Normalisation rescales numeric attributes to comparable ranges.

**Exam scores:** 55, 88, 47, 90, 75, 61, 82, 95, 68, 73. Min = 47, max = 95, range = 48, mean = 73.4, standard deviation ≈ 15.0.

**Min-max:** $x' = \frac{x - 47}{48}$ → 55→0.167, 88→0.854, 47→0, 90→0.896, 75→0.583, 61→0.292, 82→0.729, 95→1.0, 68→0.438, 73→0.542.

**Z-score:** $x' = \frac{x - 73.4}{15.0}$ → 55→-1.23, 88→0.97, 47→-1.76, 90→1.11, 75→0.11, 61→-0.83, 82→0.57, 95→1.44, 68→-0.36, 73→-0.03.

Min-max preserves shape but is outlier-sensitive; z-score centres with unit variance and suits distance-based or gradient methods.

**Past KTU question:** Apply min-max and z-score normalisation to the given exam scores.

## Quick self-check

1. **Nominal vs ordinal?** Nominal has no order; ordinal has a meaningful order.
2. **What does binning do?** Smooths noisy values by replacing them with bin statistics.
3. **Which normalisation is sensitive to outliers?** Min-max, because the range depends on extreme values.
