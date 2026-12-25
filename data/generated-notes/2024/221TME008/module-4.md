# Cadcam (221TME008) - Module 4
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Integration is what makes CAD/CAM more than drawing plus programming. This module covers computer-aided process planning, flexible manufacturing systems, rapid prototyping, simulation and the digital thread connecting design to production.

## Computer-aided process planning (CAPP)
Process planning decides operations, machines, tools, fixtures and sequence for making a part.

- Variant (retrieval) CAPP: find a similar existing plan and edit it.
- Generative CAPP: derive the plan automatically from part features and rules.
- Hybrid systems combine both.

Inputs include the part model, features, tolerances and shop-floor capabilities.

**Exam tip:** The usual comparison is variant = fast to deploy but limited to known part families; generative = flexible but hard to build.

## Flexible manufacturing systems
An FMS links CNC machines, material handling and control software to manufacture a family of parts with limited human intervention.

Components:
- machining/processing stations
- automated material handling (AGV, conveyor, robot)
- tool management and storage
- central control computer (scheduling, dispatching, monitoring)

Benefits: reduced lead time, consistent quality, low work-in-progress. Costs: high capital investment and complex planning.

**Exam tip:** Flexibility means the system adapts to part mix and volume changes - contrast it with a dedicated transfer line.

## Rapid prototyping and additive manufacturing
Additive processes build parts layer by layer from CAD models (usually tessellated):

- Stereolithography (SLA): photopolymer resin cured by laser.
- Fused deposition modelling (FDM): extruded thermoplastic filament.
- Selective laser sintering (SLS): powdered polymer or metal fused by laser.
- Laminated object manufacturing and binder jetting variants.

Workflow: CAD model -> STL tessellation -> slicing -> machine build -> post-processing.

**Exam tip:** Rapid prototyping validates form and fit; rapid tooling makes moulds; additive manufacturing produces end-use parts - know the distinction.

## Simulation, verification and the digital thread
Verification catches expensive errors before cutting metal:

- Material removal simulation detects gouges, undercuts and collisions.
- Virtual commissioning tests the controller and cell logic.
- Digital twin mirrors the physical asset for monitoring and optimisation.

Manufacturing data flows from CAD through CAPP and CAM to the shop-floor MES, with feedback closing the loop.

**Exam tip:** The phrase "digital thread" refers to traceable data continuity across the lifecycle; "digital twin" is the virtual counterpart of an operating asset.

## Quick self-check
1. What is the difference between variant and generative CAPP? Variant edits a stored plan for a similar part; generative derives the plan automatically.
2. Which additive process cures liquid photopolymer with a laser? Stereolithography.
3. What is the STL file used for in additive manufacturing? It tessellates the CAD surface into triangles for slicing and layer building.
