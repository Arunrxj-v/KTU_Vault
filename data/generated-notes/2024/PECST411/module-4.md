# Software Engineering (PECST411) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module addresses managing a software project: estimating its size and cost, managing risk, planning and staffing, controlling configuration and quality, and choosing modern deployment architectures. Estimation techniques are approximate by nature, so the emphasis is on understanding the inputs and assumptions behind each model.

## Project size metrics
- **LOC (Lines of Code)** - simple and direct, but language-dependent and known only after the fact.
- **Function points (FP)** - count user-visible functionality: external inputs, external outputs, external inquiries, internal logical files, and external interface files, adjusted by complexity factors. Language-independent.
- **Object points** - count objects such as screens, reports, and modules, weighted by complexity; useful early for GUI-heavy or component-based projects.

**Exam tip:** LOC measures *how*; function points measure *what*. FP can be estimated from requirements before coding.

## Cost estimation with COCOMO
The Constructive Cost Model estimates effort from size. Basic COCOMO:
$$E = a\,(KLOC)^b \quad\text{(person-months)}, \qquad D = c\,E^d \quad\text{(months)}$$
with constants depending on project type: organic (small, familiar) $a=2.4, b=1.05$; semi-detached (medium) $a=3.0, b=1.12$; embedded (tight constraints, hardware-bound) $a=3.6, b=1.20$. Effort is often reported in person-months; average staff size is $E/D$.

Example: organic project, 20 KLOC: $E=2.4\times20^{1.05}\approx 56$ person-months, $D=2.5\times E^{0.38}\approx 11.6$ months.

## Risk management
A risk is an uncertain event that, if it occurs, harms the project. Types include technical, schedule, cost, people, and external risks. Risk management has four steps: identification, analysis (probability x impact), planning/response (avoid, mitigate, transfer, accept), and monitoring throughout the project. A risk register records each risk with its owner and trigger.

## Planning, staffing and scheduling
Planning defines scope, tasks, milestones, and resources. Organizational structures:
- **Functional** - staff grouped by discipline; clear reporting but weak project focus.
- **Project (matrix)** - project managers share staff with functional managers; balanced but dual reporting.
- **Egoless/chief-programmer teams** - alternative team structures with different decision-making.

A Gantt chart shows tasks on the horizontal time axis with bars for duration and dependencies; it is the standard scheduling visualization.

## Configuration management and quality
Software Configuration Management (SCM) has four phases: identification of configuration items, version control, change control, and configuration auditing (with status accounting). Good SCM ensures the right version is built and shipped.

Quality management approaches:
- **ISO 9000** - a certification standard for consistent quality processes.
- **CMM (Capability Maturity Model)** - five maturity levels: initial, repeatable, defined, managed, optimizing.
- **Six Sigma** - a statistically driven defect-reduction methodology (define, measure, analyze, improve, control).

## Cloud-based software
**Virtualization** runs multiple isolated virtual machines on one host; **containers** share the host kernel and package an application with its dependencies, giving lighter, faster, more portable deployments.

Service models: **IaaS** (infrastructure: VMs, storage, networks), **PaaS** (a managed platform for deploying applications), **SaaS** (ready-to-use software over the internet).

## Microservices
A microservices architecture decomposes an application into small independently deployable services, each owning its data and communicating over APIs or events. Benefits: independent scaling and deployment, technology diversity, fault isolation. Challenges: distributed complexity, network latency, data consistency, and the need for observability. Deployment options include containers orchestration (Kubernetes), serverless functions, and service meshes.

## Quick self-check
1. Which estimation metric is independent of programming language?
   - Function points.
2. In basic COCOMO, which project type has the highest $b$ exponent?
   - Embedded ($b=1.20$).
3. What distinguishes IaaS from PaaS?
   - IaaS supplies raw infrastructure; PaaS adds a managed platform for deploying applications.
