# Artificial Intelligence In Human Resource Management (HNMET409) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Once employees are hired, AI supports performance management, engagement measurement and retention. This module covers the models used and their limits.

## Performance Management and Analytics
Performance data can be measured, predicted and supported.
- Continuous feedback systems collect peer, manager and goal data, which NLP summarises.
- Predictive performance models rank employees, but feedback loops and self-fulfilling labels are real risks.
- OKRs and 360-degree reviews generate structured data for dashboards.
- Calibration and human judgement remain essential for fairness.
- Goal alignment cascades organisational objectives into individual targets.
- Multi-rater data reduces single-manager bias but introduces rater disagreement.

## Employee Engagement and Sentiment Analysis
Engagement surveys and text capture how people feel.
- Sentiment analysis classifies open-ended comments; sarcasm and context remain hard.
- Topic modelling finds recurring complaints such as workload or recognition.
- Pulse surveys with anomaly detection flag sudden drops.
- Engagement correlates with attrition but is not by itself causal.
- Survey response bias means silent employees are underrepresented in the data.

## Attrition Prediction and Retention
Predicting who will leave enables intervention.
- A classifier trained on historical exits outputs a probability; class imbalance skews naive accuracy.
- Use precision, recall and lift rather than raw accuracy.
- Intervention targeting must consider ethics; acting on predicted attrition can stigmatise employees.
- Uplift modelling estimates who actually responds to a retention offer, not just who is at risk.
- Survival analysis models time to exit and correctly handles employees who have not left yet (censoring).

## Workforce Scheduling and Wellbeing
Optimisation balances staffing with wellbeing.
- Shift scheduling is a constraint optimisation problem over skills, demand and labour rules.
- Burnout indicators include overtime, after-hours email and leave patterns.
- Monitoring must be proportionate, transparent and lawful; excessive surveillance erodes trust.
- Explainable rules and employee consultation improve acceptance.
- Labour-law constraints such as rest periods and maximum hours are hard constraints in the optimisation.

## Quick self-check
1. **Why is accuracy misleading for attrition models?** Leavers are rare, so a model predicting nobody leaves scores high accuracy.
2. **What does uplift modelling estimate?** The causal effect of an intervention on each individual.
3. **What constrains workplace monitoring?** Lawfulness, proportionality, transparency and employee trust.
