# Concepts In Software Engineering (CST381) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module addresses software quality: what quality means, the "quality dilemma", the elements and tasks of software quality assurance (SQA), measurement and metrics, and process improvement frameworks (SPI, CMMI, ISO 9001:2000).

## Software Quality
Software quality is the degree to which a product satisfies stated and implied needs. Quality attributes include correctness, reliability, usability, efficiency, maintainability, and portability (the ISO 9126 family). Quality is not just "no bugs": it is fitness for purpose across the whole lifecycle.

**Exam tip:** Distinguish quality of the product from quality of the process - one is measured on the software, the other on how it was built.

## The Software Quality Dilemma
- Adding quality costs effort, but poor quality costs far more in rework and reputation.
- Trade-offs exist between features, time-to-market and quality; the "dilemma" is choosing where to invest.
- Some quality attributes conflict (performance vs maintainability); engineers must prioritize for the stakeholders.
- Commercial pressure can tempt teams to ship known defects; a quality culture and clear acceptance criteria counter this.

## Achieving Software Quality
Quality is achieved through the whole process, not by testing alone:
- Clear, validated requirements.
- Standards and conventions (coding, documentation, design).
- Reviews and inspections at each phase.
- Systematic testing (unit, integration, system, acceptance).
- Configuration management and change control.
- Measurement and feedback for continuous improvement.

## Elements of Software Quality Assurance
SQA is the planned, systematic set of activities ensuring quality:
- Standards, procedures and guidelines.
- Reviews and audits.
- Testing and defect management.
- Configuration management.
- Measurement and metrics.
- Training and process definition.
- Tools and environments.

## SQA Tasks
Typical tasks across a project's phases:
1. Prepare an SQA plan.
2. Review requirements and design documents.
3. Audits and compliance checks against standards.
4. Review test plans and results.
5. Track defects and metrics; report quality status to management.
6. Manage configuration and change.
7. Conduct post-mortems and feed lessons back into the process.

## Software Measurement and Metrics
Metrics quantify quality and process. They fall into categories:
- **Product metrics:** size (LOC, function points), complexity (cyclomatic), defect density, reliability (MTBF), usability.
- **Process metrics:** effort, defect detection rate, review effectiveness, cycle time.
- **Project metrics:** cost, schedule variance, productivity.
Metrics must be objective, repeatable and used to improve - not to blame individuals.

**Exam tip:** For a metric, state its formula, its unit, and one decision it informs (e.g. defect density → where to focus reviews).

## Software Process Improvement (SPI)
SPI changes how an organization works so products improve. Common cycle: assess current process → set goals → plan improvement → implement → evaluate.

## CMMI Process Improvement Framework
Capability Maturity Model Integration describes process maturity on levels:
1. **Initial** - ad hoc, chaotic.
2. **Managed** - projects plan and track; process is characterized per project.
3. **Defined** - organization-wide standard process tailored to projects.
4. **Quantitatively Managed** - process performance measured and controlled statistically.
5. **Optimizing** - continuous process improvement based on data.
CMMI contains process areas (e.g. requirements management, configuration management, causal analysis) and can be appraised for maturity. It is a framework for what to improve, not a prescription of specific tools.

## ISO 9001:2000 for Software
ISO 9001:2000 is a generic quality management system standard, applicable to software organizations. It emphasizes:
- Customer focus and process approach.
- Documented procedures and records.
- Management responsibility and resource management.
- Measurement, analysis and improvement, including corrective/preventive action.
Certification audits check that the organization follows its documented processes - it certifies process conformance, not product quality directly. ISO 9000-3 provided earlier software-specific guidance; ISO/IEC 12207 covers software lifecycle processes.

**Exam tip:** Compare CMMI (maturity levels, improvement) with ISO 9001 (conformance to a quality management system) - a favourite short-answer contrast.

## Quick self-check
1. What is defect density? - Defects per unit size (e.g. per KLOC), a product quality metric.
2. At which CMMI level is the process organization-wide defined? - Level 3 (Defined).
3. Does ISO 9001 certification guarantee product quality? - No, it certifies the quality management system and process conformance.
