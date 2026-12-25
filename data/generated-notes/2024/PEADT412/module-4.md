# Data Science Privacy & Ethics (PEADT412) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Legal frameworks turn ethical principles into enforceable duties. This module surveys data-protection law - the GDPR and the CCPA - security standards, retention rules, compliance and auditing, international standards such as ISO/IEC, and real-world case studies.

## Government regulatory frameworks
Data-protection laws typically combine principles, rights for individuals, obligations for organisations ("controllers" and "processors"), a supervisory authority and penalties.

**GDPR (EU, 2016, applicable 2018)** - the reference model:
- **Principles (Article 5):** lawfulness, fairness and transparency; purpose limitation; data minimisation; accuracy; storage limitation; integrity and confidentiality; accountability.
- **Lawful bases:** consent, contract, legal obligation, vital interests, public task, legitimate interests.
- **Rights:** access, rectification, erasure ("right to be forgotten"), restriction, portability, object, and rights around automated decision-making.
- **Duties:** privacy by design and by default, records of processing, DPIA for high-risk processing, breach notification (72 hours), data-protection officers in some cases.
- **Extraterritorial scope** for offering goods/services to EU residents.
- **Penalties:** up to 20 million EUR or 4% of global annual turnover, whichever is higher.

**CCPA (California, 2018, as amended by CPRA)** - consumer-focused: the right to know what is collected, to delete, to opt out of sale/sharing, to correct, and to non-discrimination for exercising rights. It applies to businesses above thresholds, with civil penalties and a private right of action for breaches.

**Security standards** are technical baselines: ISO/IEC 27001 (information security management), NIST CSF and 800-53, PCI-DSS for payment data, and the HIPAA security rule for health data.

## Retention policies
Retention rules say how long each class of data is kept and when it is destroyed.
- **GDPR storage limitation:** personal data is kept no longer than needed for its purpose; the retention period (or criteria) must be documented, with deletion or anonymisation at the end. Some data is kept longer for legal, accounting or scientific purposes with safeguards.
- **Seven-year retention** is a common statutory period for financial and tax records (e.g. company accounts and audit records), and legal holds can extend retention further.

Retention should be enforced technically (scheduled purges) as well as in policy, because old data is the main target of breaches and legal requests.

## Compliance and audits
Compliance means meeting the applicable laws, standards and internal policies. Evidence is gathered through:
- Records of processing activities and data maps.
- Policies, training records and DPIA reports.
- Technical checks: access reviews, encryption coverage, log retention.
- Internal audits and external certification audits (e.g. for ISO/IEC 27001), penetration tests, and privacy impact assessments.

Audits sample evidence, check that controls operate as documented, and raise findings with corrective actions. Accountability (GDPR Article 5(2)) means you must be able to *demonstrate* compliance - documentation is not optional.

## International standards
- **ISO/IEC 27001** - requirements for an information security management system (ISMS): risk assessment, controls (Annex A), continual improvement (Plan-Do-Check-Act).
- **ISO/IEC 27701** - extends it to privacy information management (PIMS).
- **ISO/IEC 29100** - privacy framework and principles.
- **ISO/IEC 25012** - data quality dimensions such as accuracy, completeness and consistency.

## Real-world case studies
- **Cambridge Analytica (2018):** an app collected data of users and friends without adequate consent and it was used for political profiling - failures of consent, purpose limitation and transparency.
- **Equifax (2017):** an unpatched server exposed records of about 147 million people - failure of patch management, data discovery and encryption.
- **Aadhaar and other national ID systems:** debates over biometric collection, consent, linkage and surveillance versus delivery of welfare benefits.
- **Hospital ransomware incidents:** availability harm; the response depends on backups and incident plans.

Lessons: most failures combine a technical gap with a governance gap; legal compliance is a floor, not a substitute for ethical judgement.

**Exam tip:** In case-study questions, name the facts, the principle(s) violated, the applicable law (e.g. GDPR article), and the corrective measure.

## Quick self-check
1. Name three GDPR principles. - Lawfulness/fairness/transparency, purpose limitation, data minimisation (also accuracy, storage limitation, integrity/confidentiality, accountability).
2. What is the maximum GDPR fine? - 20 million EUR or 4% of global annual turnover, whichever is higher.
3. What is the difference between CCPA and GDPR? - CCPA focuses on California consumers' rights to know/delete/opt out and has narrower applicability; GDPR is a comprehensive principles-based framework covering all personal-data processing in the EU.
