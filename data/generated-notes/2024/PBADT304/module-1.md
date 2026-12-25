# INTRODUCTION TO DATA SCIENCE (PBADT304) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces data in its principal forms and traces how data science emerged. It separates data science from AI, machine learning and analytics, surveys applications and process steps, and closes with ethics, tooling and research trends.

## Data and its types: structured, unstructured, semi-structured; data sets and patterns
**Definition:** Data is a collection of raw facts or observations; a data set is an organised collection of them, and a pattern is a regularity discovered in it.
- **Structured data** fits a predefined schema of rows and columns: relational tables, CSV files, spreadsheets.
- **Semi-structured data** carries some organisation through tags or keys but no rigid schema: JSON, XML, email headers.
- **Unstructured data** has no predefined model: free text, images, audio, video.
Patterns range from simple associations to trends, clusters and anomalies. **Exam tip:** examiners often give an example and ask you to classify it - justify the answer by the presence or absence of a schema.

## Brief history of data science
- Classical statistics and exploratory analysis, notably Tukey's work, laid the conceptual foundation.
- The term itself appeared in the 20th century, long before the modern industry.
- Databases and data mining/KDD in the 1990s turned analysis into an industrial activity.
- Big data and cheap compute in the 2000s, followed by deep learning in the 2010s, shaped today's field.

## Introduction to and importance of data science
**Definition:** Data science is the interdisciplinary field that extracts knowledge from data using statistics, computer science and domain expertise.
- It supports evidence-based decisions rather than intuition.
- It enables automation, personalisation and scientific discovery.

## AI, ML, DL, data science and data analytics compared
- **Artificial Intelligence (AI):** the broad goal of building systems that perform tasks requiring intelligence.
- **Machine Learning (ML):** a subset of AI in which systems learn patterns from data instead of being explicitly programmed.
- **Deep Learning (DL):** a subset of ML built on multi-layer neural networks.
- **Data Science:** a broad, end-to-end discipline covering collection, analysis, modelling, evaluation and communication.
- **Data Analytics:** the analysis-focused part, often answering specific questions through descriptive or diagnostic reporting.
**Exam tip:** remember the nesting DL ⊂ ML ⊂ AI, and that data science overlaps both analytics and machine learning.

## Real-world applications
Healthcare (diagnosis, drug discovery), finance (fraud detection, credit scoring), e-commerce (recommendation), transport, manufacturing, agriculture, education, social media, cybersecurity and government services.

## Steps in the data science process
1. **Problem definition** - frame the question and success criteria.
2. **Data collection** - gather data from databases, sensors, surveys.
3. **Data preparation** - clean, integrate and transform.
4. **Exploratory analysis** - visualise and summarise.
5. **Modelling** - apply statistics or machine learning.
6. **Evaluation** - validate on held-out data.
7. **Deployment and communication** - serve results and report them.
The process is iterative: later findings often send you back.

## Ethical and privacy implications
- Respect informed consent; collect only what is needed.
- Protect personal data with anonymisation or pseudonymisation and strong security.
- Watch for bias and unfair outcomes, and keep models transparent and accountable.
- Follow legal and institutional data-protection rules.

## Tools and skills needed
- **Platforms:** cloud services (AWS, Azure, GCP) and notebook environments.
- **Tools:** Jupyter, Git, visualisation dashboards.
- **Frameworks:** scikit-learn, TensorFlow, PyTorch, Apache Spark.
- **Languages:** Python, R, SQL.
- **Databases:** relational (PostgreSQL, MySQL), NoSQL (MongoDB) and data warehouses.
- **Libraries:** pandas, NumPy, matplotlib, seaborn.
- **Skills:** mathematics and statistics, programming, domain knowledge and communication.

## Current trends and major research challenges
- **Trends:** big data, automated machine learning, generative AI, edge/IoT analytics and responsible AI.
- **Challenges:** data quality, scalability, privacy and security, interpretability, bias and reproducibility.

## Quick self-check
1. Is a JSON record structured, semi-structured or unstructured? - Semi-structured: it has keys but no fixed schema.
2. How do DL, ML and AI relate? - DL is a subset of ML, which is a subset of AI.
3. What is the first step of the data science process? - Defining the problem and success criteria.
