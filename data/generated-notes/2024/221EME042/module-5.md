# Production & Operations Management (221EME042) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers quality management, maintenance and modern improvement philosophies such as lean, Six Sigma and total productive maintenance. These ideas determine how reliably an operation delivers what it planned.

## Quality management

Quality is the degree to which a product or service meets requirements. Quality management coordinates planning, assurance, control and improvement.

Key points:
- **Quality control** inspects output; **quality assurance** builds quality into the process.
- Costs of quality: prevention, appraisal, internal failure, external failure.
- Deming, Juran and Crosby shaped modern quality thinking (continuous improvement, fitness for use, zero defects).
- Seven basic tools: Pareto chart, cause-and-effect (fishbone) diagram, check sheet, histogram, control chart, scatter diagram, flowchart.

**Exam tip:** Prevention is usually the cheapest quality cost; external failure is the most expensive.

## Statistical process control (SPC)

SPC uses samples to monitor whether a process is stable and capable.

Key points:
- Control charts distinguish common-cause (random) from special-cause variation.
- For variable data: \(\bar{X}\) and \(R\) charts. For attribute data: \(p\), \(c\) charts.
- Control limits (e.g. \(\bar{X} \pm 3\sigma_{\bar{X}}\)) are based on process variation, not specification limits.
- Process capability indices:
\[
C_p = \frac{USL - LSL}{6\sigma}, \qquad
C_{pk} = \min\left(\frac{USL-\mu}{3\sigma}, \frac{\mu-LSL}{3\sigma}\right)
\]

Tiny example: \(C_{pk} < 1\) means the process is not capable of meeting specifications; \(C_{pk} \ge 1.33\) is often the target.

## Six Sigma and lean

**Six Sigma** aims at fewer than 3.4 defects per million opportunities by reducing variation, structured as DMAIC (Define, Measure, Analyse, Improve, Control).

**Lean** removes waste (muda): overproduction, waiting, transport, over-processing, inventory, motion, defects. Tools: value-stream mapping, 5S, kanban, poka-yoke, standard work.

Key points:
- Lean stresses flow, pull and continuous improvement (kaizen).
- Six Sigma stresses data-driven variation reduction.
- Both need top-management commitment and employee involvement.

**Exam tip:** Remember the seven wastes and the DMAIC phases; they are frequent short-answer questions.

## Maintenance management

Maintenance keeps equipment available and reliable.

Key types:
- **Breakdown (corrective)** maintenance – repair after failure.
- **Preventive** maintenance – scheduled servicing before failure.
- **Predictive** maintenance – condition monitoring (vibration, temperature, oil analysis).
- **Total Productive Maintenance (TPM)** – operator involvement, autonomous maintenance, aiming for zero breakdowns.

Key measures:
\[
\text{Availability} = \frac{MTBF}{MTBF + MTTR}
\]
where MTBF is mean time between failures and MTTR is mean time to repair.

Tiny example: MTBF = 90 h, MTTR = 10 h → availability = 90%.

## Recent trends

- Industry 4.0: IoT sensors, digital twins, automation, analytics.
- Agile and mass customisation.
- Sustainable operations: green supply chains, circular economy.
- Supply-chain resilience and risk management after recent disruptions.

## Quick self-check
1. List the seven basic quality tools. — Pareto, fishbone, check sheet, histogram, control chart, scatter diagram, flowchart.
2. What does DMAIC stand for? — Define, Measure, Analyse, Improve, Control.
3. Compute availability if MTBF = 80 h and MTTR = 20 h. — 80/100 = 80%.
