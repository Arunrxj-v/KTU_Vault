# Digital Manufacturing (MR308) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module traces manufacturing from manual and traditional methods to digital engineering, introduces Industry 4.0, and surveys the digital tools used from conceptual design through CNC part programming.

## Manufacturing evolution and digital manufacturing
Traditional manufacturing relies on paper drawings, manual machines and hard tooling. Digital manufacturing uses computer-based models, simulation and data throughout the product lifecycle: design, analysis, planning, production and service. Benefits include shorter lead time, fewer errors, virtual prototyping, flexibility and traceability.

## Industry 4.0: concept, principles and technologies
Industry 4.0 is the fourth industrial revolution: cyber-physical systems, the Internet of Things, big data, cloud computing, AI and additive manufacturing. Its design principles are interconnection, information transparency, decentralised decisions and technical assistance. Key technologies include IoT, cloud computing, digital twins, AR, robots, 3D printing and AI/ML.

## Common tools and product design practices
Common tools are CAD for modelling and drafting, CAE for analysis (FEA, CFD, thermal), CAM for machining, PLM for lifecycle management and data management. Product design practices run from requirement capture and conceptual design through detailed modelling, analysis, optimisation, prototyping and testing, with design for manufacturing and assembly in mind.

## Conceptual design, CAD and CAE
Conceptual design explores function and form; CAD creates parametric geometry; CAE validates it by finite element stress, thermal, modal and flow analysis, allowing virtual testing before a prototype exists.

## Process planning and CAPP
Process planning decides the sequence of operations, machines, tools, fixtures and parameters. Computer-aided process planning is either **variant** (retrieve and modify a standard plan) or **generative** (derive the plan from rules and features). Its flow is part design → feature recognition → operation selection → sequencing → resource assignment → NC code.

## CNC machines and G/M code programming
CNC machines use a controller to move axes with servomotors. **G codes** are preparatory (G01 linear interpolation, G02/G03 circular, G90 absolute, G91 incremental, G21 metric units), while **M codes** are machine functions (M03 spindle on, M05 spindle stop, M08 coolant on, M30 program end). A snippet:

```
G21 G90 G01 X50 Y25 F200
M03 S1500
...
M30
```

**Automated code generation:** CAM software converts the CAD model and process plan into toolpaths and G/M code, post-processed for a specific machine. Benefits are complex geometry, consistency and simulation/verification; challenges are accurate machine models, collision checking and setup data.

## Quick self-check
1. **CAD vs CAE?** CAD creates the geometry; CAE analyses it.
2. **What does M03 do?** Starts the spindle clockwise.
3. **Variant vs generative CAPP?** Variant retrieves and edits an existing plan; generative derives a new plan from rules and features.
