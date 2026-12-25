# Artificial Intelligence In Human Resource Management (HNMET409) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Talent acquisition is the most mature AI application area in HR. This module follows the pipeline from job posting to offer and examines where algorithms help and where they harm.

## Job Analysis and Posting
Job descriptions define requirements and attract candidates.
- NLP extracts skills and competencies from postings and standardises job titles.
- Structured, inclusive language widens the applicant pool; biased wording is detectable statistically.
- Skill taxonomies allow consistent matching of internal and external candidates.
- Optimised posting channels and timing improve reach.
- Competency frameworks link job analysis to later training and appraisal.

## Resume Parsing and Screening
Automated screening ranks applicants at scale.
- Parsers extract education, experience and skills into structured fields; formats vary and errors propagate.
- Similarity scoring matches candidate profiles to job requirements.
- Keyword filters are simple but brittle and can exclude qualified non-traditional candidates.
- Explainability matters: candidates and regulators increasingly demand reasons for rejection.
- Ranking models should be validated against later job performance, not only against recruiter choices.

## AI Assessed Testing and Interviews
Assessment extends beyond resumes.
- Gamified and cognitive tests score problem-solving and personality traits.
- Video interviews with NLP-based scoring are technically possible but their validity is contested.
- Chatbots handle scheduling and candidate questions, improving the candidate experience.
- Structured interviews remain more predictive than unstructured ones, even when AI-assisted.
- Assessment centres that combine tests with human assessors improve validity at higher cost.

## Bias and Fairness in Hiring
Algorithmic hiring inherits and can amplify bias.
- Historical labels encode past discrimination; a model trained on successful hires learns it.
- Proxy features such as postcode, school or hobbies correlate with protected attributes.
- Mitigations include auditing outcome rates by group, removing proxies, using structured data and retaining human review.
- Metrics such as demographic parity and equal opportunity cannot all be satisfied simultaneously.

## Quick self-check
1. **Why can a resume-screening model be biased?** It learns from historically biased hiring labels and proxy features.
2. **What is a proxy feature?** A variable correlated with a protected attribute without being one.
3. **Why do structured interviews still matter?** They are empirically more predictive than unstructured ones.
