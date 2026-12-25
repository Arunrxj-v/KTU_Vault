# TOTAL QUALITY MANAGEMENT (IC364) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module examines quality as experienced by customers, the reliability of products, and the statistical tools used to measure and improve quality. It covers customer perception, satisfaction and retention, failure analysis and the bathtub curve, the seven quality tools, and basic statistics. These are the analytical foundations of TQM.

## Service Quality and Customer Perception
- Customer perception is the subjective view of quality formed from expectations versus actual experience.
- Service quality dimensions: tangibles, reliability, responsiveness, assurance and empathy.
- Gap between expectation and perception drives dissatisfaction.
- Quality is ultimately defined by the customer's perception.

## Customer Satisfaction, Complaints and Retention
- Customer satisfaction results when performance meets or exceeds expectations.
- Complaint handling is an opportunity: fast, fair and empathetic responses can restore loyalty.
- Customer retention is cheaper than acquisition; loyal customers are more profitable.
- Measurement: surveys, complaint logs, loyalty and churn metrics.

**Exam tip:** Explain why a complaint can be an opportunity rather than just a problem.

## Reliability: Definition and Key Elements
- Reliability is the probability that an item performs its required function for a specified time under stated conditions.
- Key elements: probability, intended function, time duration and operating conditions.
- Reliability is a design characteristic, not merely a quality-control issue.
- Common measures: reliability function R(t), failure density f(t), failure rate λ(t).

## Failure Analysis: Failure Density, Failure Rate, Probability of Failure
- Failure density f(t) describes the distribution of failures over time; the cumulative distribution F(t) is the probability of failure by time t, with R(t) = 1 − F(t).
- Failure rate λ(t) = f(t)/R(t) (hazard rate), often expressed in failures per hour or FIT.
- Mean time to failure: MTTF = ∫0∞ R(t) dt.
- For a constant failure rate, R(t) = e^(−λt) and MTTF = 1/λ.

## Bathtub Curve
- The bathtub curve plots failure rate against time with three regions.
- Infant-mortality region: decreasing failure rate due to manufacturing defects (burn-in helps).
- Useful-life region: roughly constant failure rate, random failures.
- Wear-out region: increasing failure rate as components age; preventive replacement helps.

**Exam tip:** Sketch the bathtub curve and name the cause of failures in each region.

## Mean Time to Failure (MTTF)
- MTTF = ∫0∞ R(t)dt = 1/λ for a constant failure rate.
- MTBF (mean time between failures) applies to repairable systems; MTTF to non-repairable items.
- Availability = MTBF/(MTBF + MTTR) for repairable systems.
- MTTF is estimated from life-test data, often assuming an exponential distribution.

## Seven Tools of Quality
- Check sheet: structured tally of events.
- Histogram: distribution of measured values.
- Pareto chart: prioritises problems (80/20 rule).
- Cause-and-effect (fishbone/Ishikawa) diagram: categories of causes (man, machine, material, method, measurement, environment).
- Scatter diagram: relationship between two variables.
- Control chart: monitors process stability over time.
- Flow chart: maps the process steps.

**Exam tip:** Match each tool to the type of problem it addresses.

## Statistical Fundamentals: Central Tendency and Dispersion
- Measures of central tendency: mean, median and mode.
- Measures of dispersion: range, variance, standard deviation and coefficient of variation.
- Mean x̄ = Σx/n; sample standard deviation s = √[Σ(x − x̄)²/(n − 1)].
- Variation matters as much as the average for quality; lower variation means more consistent output.

## Population and Sample, Normal Curve
- A population is the entire set of items; a sample is a subset used for inference.
- Sampling must be random and representative to avoid bias.
- The normal curve is bell-shaped and symmetric, characterised by μ and σ: about 68.3% of values lie within μ ± σ, 95.4% within μ ± 2σ and 99.7% within μ ± 3σ.
- Process capability compares specification limits to ±3σ of the process (Cp, Cpk).

**Exam tip:** Use the 68-95-99.7 rule for quick numerical questions.

## Quick self-check
1. Define reliability. → The probability of performing a required function for a specified time under stated conditions.
2. Which region of the bathtub curve has an increasing failure rate? → The wear-out region.
3. What does a Pareto chart show? → The few causes that account for most problems, in descending order.
