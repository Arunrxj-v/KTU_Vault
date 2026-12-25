# Data Science Privacy & Ethics (PEADT412) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module focuses on privacy itself: its history and degrees, modern risks, anonymity, data validity, errors in processing and model design, algorithmic fairness, ownership, integrity and the Five C's, anonymisation techniques, key ethical issues and open data.

## Privacy: concepts and history
The right to be let alone (Warren and Brandeis, 1890) is the classic starting point. Westin defined privacy as the claim of individuals to control how information about them is communicated. Modern law adds informational privacy: control over personal data.

**Degrees of privacy** range from absolute secrecy, through selective disclosure to close trusted parties, to public information - privacy is not binary but context-dependent.

**Modern privacy risks** include mass surveillance, re-identification of "anonymous" datasets, inference from metadata, profiling, data breaches and the aggregation of scattered records. Netflix prize and AOL search log incidents showed that removing names is not enough.

**Anonymity** means the identity of the data subject cannot be determined. It protects expression and research, but can enable abuse; accountability mechanisms must balance it.

## Data validity, attributes and measures
**Data validity** asks whether the data measures what it claims to measure (construct validity) and is accurate for the purpose. The **choice of attributes** (features) and **measures** (metrics) shapes what the analysis can find: including a proxy variable such as ZIP code can import racial or economic bias.

## Errors in data processing, model design and fairness
- **Processing errors:** missing values, duplicates, wrong units, outliers, transcription and joining errors. Validate at ingestion and clean with documented rules.
- **Model design errors:** leakage between train and test, overfitting, an inappropriate target variable, ignoring confounders, feedback loops where predictions shape the future data.
- **Algorithmic fairness:** discrimination can be *disparate treatment* (using a protected attribute) or *disparate impact* (a neutral rule harms one group more). Formal fairness notions conflict with one another - demographic parity (equal positive rates), equal opportunity (equal true-positive rates), calibration. ProPublica vs COMPAS is the classic debate: the tool was calibrated but had different error rates across races.

## Data ownership and integrity
**Data ownership** asks who has rights over data: the individual, the organisation collecting it, or society. Positions range from treating personal data as property of the subject to stewardship models where organisations hold data in trust under legal duties.

**Data integrity** means the data is complete, consistent and trustworthy through its lifecycle. **Biased data** systematically misrepresents a group (sampling, historical or measurement bias); **unbiased data** is representative of the population it claims to describe. **Fairness** in the ethical sense asks whether outcomes and processes are just, not merely statistically equal.

## Five C's of data
A common ethical framework for responsible data use:
- **Consent** - people agree to the use, and the use stays within what they agreed to.
- **Clarity** - purposes and methods are understandable and explained.
- **Consistency** - the same rules apply across datasets and over time.
- **Control** - people can access, correct and withdraw.
- **Consequences** - developers consider and are answerable for the effects.

(In data-quality practice the Five C's are sometimes Completeness, Consistency, Correctness, Currency and Conformity - a different use of the same phrase.)

## Anonymisation
Removing direct identifiers (names, IDs) is **pseudonymisation** - still personal data because a key exists.
- **Generalisation** - replace exact values with ranges.
- **Suppression** - remove values.
- **k-anonymity** - each record is indistinguishable from at least k-1 others on the quasi-identifiers.
- **l-diversity** - each equivalence class has at least l distinct sensitive values (fixes homogeneity attacks).
- **Differential privacy** - add calibrated noise so the output changes little whether any single person is in the dataset, giving a mathematical guarantee.

## Key issues and open data
Key ethical issues: consent and secondary use, surveillance, discrimination by proxies, opacity (the "black box"), accountability gaps, ownership and the digital divide.

**Open data** is data freely available for anyone to use and share. Features: availability and access, reuse and redistribution, universal participation, openness and interoperability (machine-readable formats, open licences). Benefits include transparency and innovation; risks include re-identification, interpretation errors and misuse by combining datasets - so open data needs review and care.

**Exam tip:** For fairness questions, define the metric, show its formula, and note that metrics conflict - do not claim one is always right.

## Quick self-check
1. Difference between pseudonymisation and anonymisation? - Pseudonymisation keeps a re-identification key; anonymisation aims to make re-identification infeasible.
2. What attack does l-diversity fix? - The homogeneity attack on k-anonymity.
3. Demonstrate disparate impact with an example. - A hiring rule that rejects a group at a much higher rate even without using the protected attribute.
