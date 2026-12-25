# Data Science Privacy & Ethics (PEADT412) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Data science work starts long before modelling: who may use the data, what risks it carries, and how it was collected all matter. This module covers data access and risk, sensitive data and contexts, security and retention, the core principles of data ethics, and the ethical collection and use of data.

## Data access, analysis and risk mitigation
Data access is the right and ability to read or process data. Access should follow the principle of least privilege - only those who need the data, for the stated purpose, with the minimum permissions. Analysis multiplies risk because combining datasets can reveal facts no single dataset contains (linkage and re-identification).

Risk mitigation measures:
- Purpose limitation and data minimisation (collect only what is needed).
- De-identification and aggregation before analysis.
- Access controls, audit logs, secure environments.
- Retention limits - delete when the purpose is served.

## Risks, harms and benefit assessment
Before a project, assess who is affected and how. A risk is the possibility of a harm; a harm is the actual damage. Classes of harm include:
- **Individual:** embarrassment, discrimination, financial loss, identity theft.
- **Group/community:** stereotyping, stigma of a class of people.
- **Institutional/societal:** loss of trust, erosion of autonomy, chilling effects.

A benefit assessment weighs the expected value of the analysis against these harms and asks whether a less intrusive method achieves the same goal. Documenting the assessment supports accountability.

## Sensitive data and sensitive contexts
Sensitive data is information whose disclosure could cause significant harm or discrimination: health, biometrics, sexual orientation, religion, political opinion, financial and criminal records, precise location, children's data. GDPR treats special categories as needing stronger protection.

Context matters: the same data can be sensitive in one setting and harmless in another. Contextual integrity (Nissenbaum) says information flows are appropriate when they match the norms of the context in which the data was shared - research data reused for marketing breaks that norm even if the data is "anonymous".

## Data security and retention
Security relies on the CIA triad: **confidentiality** (only authorised access), **integrity** (accuracy, no tampering), **availability** (accessible when needed). Controls include encryption at rest and in transit, authentication, access control, backups and monitoring.

Data retention policies state how long data is kept and how it is destroyed. Keeping data longer than necessary increases exposure; legal or audit requirements may force a minimum retention.

## Data ethics: principles
Data ethics studies the moral problems raised by data collection, processing and use - it concerns the conduct, not just the legal compliance.
- **Privacy** - respecting autonomy over personal information.
- **Transparency** - explaining what data is used, how and why.
- **Fairness and bias** - avoiding unjust disparate treatment or outcomes.
- **Accountability** - someone is answerable for the outcomes of the system.
- **Security** - protecting data from misuse and breach.
- **Data quality** - accurate, relevant, timely data, since bad data causes bad decisions.

## Data collection and ethical use
Collection should be lawful, with informed consent where required, minimal, and proportionate. Ethical use adds: honour the consent given (no mission creep), do not use data to manipulate or discriminate, be honest about uncertainty, and give people a way to question or contest decisions about them. The Menlo Report and the Belmont principles (respect for persons, beneficence, justice) are useful frameworks.

**Exam tip:** Use concrete examples - Cambridge Analytica for consent and misuse, medical data for sensitivity - and name the principle each example illustrates.

## Quick self-check
1. What is the CIA triad? - Confidentiality, integrity, availability.
2. Why does combining datasets increase risk? - Linkage can re-identify people even from "anonymous" data.
3. What does contextual integrity require? - Information flows that match the norms of the context where data was given.
