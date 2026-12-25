# Business Analytics (ADT402) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces business analytics: its evolution, scope, and how analytics resources are aligned with organisational goals. It then surveys applications across functional areas, the four types of decision models, the data-modelling approach and the 5 V's, and closes with practical data cleaning and outlier diagnostics.

## Evolution, scope and resource alignment
- **Business analytics (BA)** is the systematic use of data and quantitative methods to support business decisions; it sits at the intersection of statistics, management science, MIS and machine learning.
- It evolved from management-science/operations-research models and periodic MIS reports, and expanded rapidly with cheap storage, big data platforms and predictive algorithms.
- **Scope:** reporting and dashboards, forecasting, optimisation, risk scoring, and text/web analytics.
- **Resource alignment** means matching analytical talent, tools, data infrastructure and budget to the organisation's strategic priorities, so that analytics effort supports the decisions that matter.

## Applications of business analytics
- **Finance:** budgeting, profitability analysis, cash-flow forecasting.
- **Sensitivity analysis:** how the output of a model changes when an input assumption changes.
- **Human resource management:** workforce planning, attrition prediction, recruitment analytics.
- **Market share estimation:** sizing demand and tracking competitive position.
- **Recovery management:** collections, debt recovery prioritisation.
- **Risk management and portfolio stress testing:** measuring exposure under adverse scenarios.
- **Fraud detection and prediction:** anomaly scoring in transactions and claims.

**Exam tip:** Be ready to name an application and the analytics type it uses (e.g., fraud detection is predictive/prescriptive).

## Decision models and their types
A decision model is a simplified representation of a decision situation, with decision variables, uncontrollable inputs and an objective.
- **Descriptive:** what happened? (KPIs, dashboards, visualisation)
- **Diagnostic:** why did it happen? (drill-down, correlation, root-cause)
- **Predictive:** what is likely to happen? (regression, classification, forecasting)
- **Prescriptive:** what should be done? (optimisation, simulation, decision analysis)

**Exam tip:** Remember the order "descriptive → diagnostic → predictive → prescriptive"; the later stages add increasing business value but need increasing data maturity.

## Data modelling approach
- **Data organisation:** how data is collected, stored and structured (tables, records, fields) before modelling.
- **Structured vs unstructured data:** structured data fits a fixed schema (numbers, dates, categories in rows/columns); unstructured data is text, images, audio, video or logs that need processing before analysis.
- **The 5 V's of business analytics:** Volume (size), Velocity (speed of generation), Variety (different formats), Veracity (quality/trustworthiness), Value (usefulness to the decision).
- **Data analytics framework:** data acquisition → preparation → modelling → evaluation → deployment → monitoring.
- **Analytics tools:** licensed/commercial (e.g., Tableau, SAS) versus open source (e.g., R, Python, KNIME). Licensed tools usually offer support and polished interfaces; open-source tools offer flexibility and lower cost.

## Data cleaning and outlier diagnostics
- Data cleaning fixes missing values, duplicates, inconsistent formats, wrong data types and invalid ranges before analysis.
- **Outliers** are observations that deviate markedly from the rest of the data. They may be errors or genuine rare events.
- **Diagnostics:** box plots, histograms, scatter plots, z-scores and the IQR rule.
- **IQR rule:** an observation is a suspect outlier if it lies outside `Q1 - 1.5×IQR` or `Q3 + 1.5×IQR`, where `IQR = Q3 - Q1`. A z-score `|x - μ| / σ > 3` flags outliers for roughly normal data.
- **Treatment:** correct or delete erroneous values, cap (winsorise), transform, or retain genuine extreme values and use robust methods.

**Exam tip:** Cleaning is often 60-80% of analytics effort - a favourite one-line question.

## Quick self-check
1. Name the four decision-model types in order. — Descriptive, diagnostic, predictive, prescriptive.
2. What are the 5 V's? — Volume, velocity, variety, veracity, value.
3. State the IQR outlier rule. — Outside Q1 − 1.5·IQR or Q3 + 1.5·IQR.
