# INDUSTRIAL AND SYSTEMS ENGINEERING (MET305) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers quality management (concepts, TQM, ISO, Six Sigma and quality circles), statistical quality control (process capability, variation, X̄ and R charts, acceptance sampling) and reliability engineering (failure causes, bathtub curve, system reliability and life testing).

## Quality Management Concepts

- **Quality:** fitness for use and conformance to requirements - the degree to which characteristics meet needs.
- **Quality planning:** defining standards and how to meet them. **Quality control:** monitoring results and correcting deviations. **Quality assurance:** planned activities that ensure processes will produce quality. **Quality management:** coordinating all of these across the organisation.
- **TQM:** customer focus, leadership, involvement of people, process approach, continual improvement, factual decision-making and supplier relationships.
- **ISO 9000:** family of standards for quality management systems, assessed by certification audits.
- **Six Sigma:** a data-driven methodology targeting 3.4 defects per million opportunities; DMAIC - define, measure, analyse, improve, control - with trained "belts".
- **Quality circle:** a small voluntary group of workers who identify and solve quality problems with training and management support.

**Exam tip:** Distinguish quality assurance (prevention-oriented, process-focused) from quality control (detection-oriented, product-focused).

## Statistical Quality Control (SQC)

- **Causes of variation:** common (random, inherent) causes and assignable (special) causes; control charts detect the latter.
- **Control charts for X̄ and R:** the X̄ chart monitors the process mean, and the R chart monitors variability. Using standard constants: UCL_X̄ = X̄̄ + A2·R̄, LCL_X̄ = X̄̄ - A2·R̄; UCL_R = D4·R̄, LCL_R = D3·R̄ (e.g., for n = 5, A2 ≈ 0.577, D4 ≈ 2.114, D3 ≈ 0). A process is in control when points lie within limits without trends or runs.
- **Process capability:** Cp = (USL - LSL)/(6σ) measures potential capability from spread alone; Cpk = min[(USL - μ)/(3σ), (μ - LSL)/(3σ)] also accounts for centring. Cp ≥ 1 is minimally acceptable; Cpk ≥ 1.33 is commonly regarded as good.
- **Acceptance sampling:** deciding to accept or reject a lot from a sample; the operating characteristic (OC) curve plots probability of acceptance against lot fraction defective; AQL, LTPD, producer's risk (α) and consumer's risk (β) define sampling plans (n, c).

## Reliability Engineering

- **Definition:** the probability that an item performs its required function for a stated period under stated conditions.
- **Causes of failures:** design flaws, material defects, manufacturing variation, wear, misapplication and environmental stress.
- **Bathtub curve:** infant mortality (decreasing failure rate), useful life (constant rate) and wear-out (increasing rate).
- **System reliability:** for independent components in series, R_s = ΠR_i; in parallel (redundancy), R_s = 1 - Π(1 - R_i); k-out-of-n configurations are intermediate.
- **Life testing:** testing samples under specified conditions to estimate failure-time distributions (exponential, Weibull), MTBF and maintainability; accelerated life testing applies higher stress to shorten test time.

**Exam tip:** Adding a parallel redundant component raises system reliability; a series system is only as reliable as its weakest link.

## Quick self-check

1. Compare Cp and Cpk. - Cp measures potential capability (spread only); Cpk includes process centring.
2. Name the three regions of the bathtub curve. - Infant mortality, useful life and wear-out.
3. Two components of reliability 0.9 in parallel - what is the system reliability? - 1 - 0.1 × 0.1 = 0.99.
