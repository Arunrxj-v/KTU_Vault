# Process Automation (IC403) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module looks at automation beyond the control loop: software robots, business-process management, artificial intelligence and machine learning, and the integration and data infrastructure that connect them. The emphasis is on definitions, typical applications, tools and platforms, and on how these technologies complement each other in a modern automated enterprise.

## Robotic Process Automation (RPA)
RPA uses software robots ("bots") to mimic rule-based, repetitive human actions across applications and user interfaces, such as data entry, copying between systems, e-mail handling and form filling.

- It works at the user-interface level, so it is non-intrusive and needs little change to existing systems.
- Best suited to high-volume, deterministic, digital tasks; attended bots assist a user, unattended bots run from an orchestrator on a schedule.
- **Applications:** invoice processing, order entry, bank reconciliation, report generation, customer onboarding, payroll and KYC checks.
- **Tools and platforms:** UiPath, Automation Anywhere, Blue Prism, Microsoft Power Automate and WorkFusion; open-source options include Robot Framework and TagUI.

**Exam tip:** RPA is not AI: it follows rules and fails on exceptions unless it is combined with OCR, NLP or ML (so-called intelligent automation).

## Business Process Management (BPM)
BPM is a discipline and a technology for modelling, automating, executing, monitoring and continuously improving end-to-end business processes.

- **Lifecycle:** discover → model → execute → monitor → optimise.
- **Tools and platforms:** Camunda, Bonita, Appian, Pega, IBM Business Automation Workflow, Signavio and ARIS, often using the BPMN notation.
- BPM coordinates work across systems, people and departments, and provides process analytics such as cycle time and bottleneck reports.
- **BPM vs RPA:** BPM redesigns and orchestrates the whole process (top-down); RPA automates individual repetitive tasks without changing the process (bottom-up). They are complementary: a BPM workflow can call a bot for a step that has no API.

**Exam tip:** For a comparison question, give the scope (end-to-end vs task), the approach (integration vs UI), the process change (redesign vs none) and the complementarity.

## Artificial Intelligence and Machine Learning
- **AI** is the broad field of machines performing tasks that normally require human intelligence: perception, reasoning, learning and language.
- **ML** is a subset of AI in which models learn patterns from data instead of following explicit rules. Main types are supervised, unsupervised and reinforcement learning; deep learning uses multi-layer neural networks.
- **Applications in process automation:** predictive maintenance, soft sensors (inferring quality from measurable variables), anomaly and fault detection, model predictive control, quality prediction, computer-vision inspection, and document processing with OCR and NLP.
- **Tools and platforms:** Python with scikit-learn, TensorFlow and PyTorch; MATLAB; cloud AutoML services such as Azure Machine Learning, AWS SageMaker and Google Vertex AI; industrial analytics platforms.

**Exam tip:** State the hierarchy AI ⊃ ML ⊃ deep learning, and give one concrete plant example each for maintenance, quality and control.

## Integration and Data Management
These layers let automation systems and business systems share reliable information.

- **Integration platforms:** OPC UA, Modbus and MQTT at the plant edge; REST APIs, message brokers such as Kafka, enterprise service buses and iPaaS products (MuleSoft, Boomi) at the enterprise level.
- **Data management tools:** relational and time-series databases, historians (e.g. PI), data lakes and warehouses, ETL pipelines, master data management, data governance and backup.
- **Data analysis and reporting:** dashboards and BI tools (Power BI, Tableau, Grafana), spreadsheets, Python/R analytics, and automated reports and alerts.

Consistent tag names, timestamps and data quality are what make the automation pyramid work; without them, analytics and AI cannot be trusted.

**Exam tip:** Distinguish the three roles: integration moves data, data management stores and governs it, and analysis/reporting turns it into decisions.

## Quick self-check
1. Name two RPA tools.
   Answer: UiPath and Automation Anywhere (also Power Automate or Blue Prism).
2. What is the main difference between BPM and RPA?
   Answer: BPM manages and redesigns end-to-end processes, while RPA automates repetitive tasks without redesigning the process.
3. Which protocol is widely used for secure plant-to-IT interoperability?
   Answer: OPC UA (MQTT is also common at the edge).
