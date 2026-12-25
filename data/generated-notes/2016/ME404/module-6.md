# Industrial Engineering (ME404) - Module 6
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Quality control and inspection keep products within specification, while reliability engineering predicts how long they will last. This module covers testing, process capability, statistical quality control charts, reliability and the modern quality philosophies.

## Inspection and testing methods
Inspection checks materials, parts or products against specifications (gauges, measurement, visual checks). Testing may be:
- **Destructive:** the sample is damaged (tensile, impact, fatigue, hardness tests) - usable only on samples.
- **Non-destructive (NDT):** the part survives (visual, dye penetrant, magnetic particle, ultrasonic, radiography, eddy current) - usable on finished products and in service.

**Exam tip:** NDT is preferred for costly or critical parts because every piece can be tested.

## Process capability
Process capability compares the natural spread of the process (6σ) with the tolerance:
`Cp = (USL − LSL) / (6σ)`
`Cpk = min[(USL − μ)/(3σ), (μ − LSL)/(3σ)]`
Cp measures potential capability; Cpk measures actual capability and penalises off-centre processes. Cp/Cpk ≥ 1.33 is generally considered capable.

## Statistical quality control
Variation has two causes: **chance (common)** causes inherent in the process and **assignable (special)** causes such as tool wear or bad material. SQC detects assignable causes using control charts.
**X̄ and R charts** (subgroups of size n):
- R chart: `UCL = D4 R̄`, `LCL = D3 R̄`, centre line R̄.
- X̄ chart: `UCL = X̄̄ + A2 R̄`, `LCL = X̄̄ − A2 R̄`.
The constants A2, D3 and D4 depend on n. Points outside the limits, or trends and runs, show the process is out of control.

## Reliability
Reliability R(t) is the probability that an item performs its function for a stated time under stated conditions.
- Failure rate λ, mean time between failures `MTBF = 1/λ`.
- For constant failure rate, `R(t) = e^(−λt)`.
- **Bathtub curve:** infant mortality (decreasing λ), useful life (constant λ), wear-out (increasing λ).
- **Series system:** `Rs = R1 × R2 × ... × Rn` (weakest link).
- **Parallel (redundant) system:** `Rs = 1 − (1 − R1)(1 − R2)...`.
- **Life testing:** run samples to failure to estimate λ, MTBF and the failure distribution.

## Modern quality concepts
- **TQM:** customer focus, continuous improvement, employee involvement, process approach, fact-based decisions; Deming's PDCA cycle.
- **ISO 9000 family:** requirements for a quality management system and its auditing.
- **Six Sigma:** reduce defects to 3.4 per million opportunities using DMAIC (Define, Measure, Analyse, Improve, Control).
- **Quality circles:** small voluntary groups of workers who identify and solve quality problems.

## Quick self-check
1. What does Cpk indicate? - How well a process is centred within tolerance, accounting for both spread and mean shift.
2. Why does the bathtub curve have three regions? - Infant mortality, random (useful-life) failures and wear-out.
3. Find the reliability of two components in series each with R = 0.9. - 0.9 × 0.9 = 0.81.
