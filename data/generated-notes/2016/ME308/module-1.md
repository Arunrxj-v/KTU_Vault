# COMPUTER AIDED DESIGN AND ANALYSIS (ME308) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces computer-aided design: its history and industrial use, the comparison with traditional drafting, geometric and solid modelling, CAD/CAM/CAE/CAPP packages, hardware and interaction devices, graphics standards and exchange formats, display systems, and newer developments such as PDM and PLM.

## Historical development and industrial look at CAD
Computer graphics began in the 1960s (Ivan Sutherland's Sketchpad, 1963, and General Motors' DAC-1). The 1970s brought turnkey CAD systems on minicomputers; the 1980s saw microcomputer-based drafting; the late 1980s and 1990s introduced parametric, feature-based solid modelling (Pro/ENGINEER, SolidWorks, CATIA, NX); the 2000s added PLM integration, cloud collaboration, generative design and AI-assisted tools.

Industries that rely on CAD include automotive, aerospace, consumer products, electronics, moulds and dies, architecture and medical devices. Typical uses are conceptual design, detail design, analysis, simulation, documentation and manufacturing planning.

## CAD versus traditional design
Traditional design uses drawing boards, instruments and paper drawings, and is slow to revise.
CAD offers:
- Speed and accuracy, with automatic dimensioning
- Easy modification and reuse of geometry
- Three-dimensional visualisation and animation
- Direct integration with analysis and manufacturing
- Digital storage, version control and collaboration

**Exam tip:** Exam questions often ask for a point-by-point comparison; quote speed, accuracy, editing, visualisation, storage and integration.

## Basics of geometric and solid modelling
- **Wireframe modelling:** only edges and vertices; ambiguous and has no surface information.
- **Surface modelling:** mathematical surfaces (planes, cylinders, free-form patches); used where appearance matters.
- **Solid modelling:** closed, watertight volumes with complete geometry and topology; supports mass properties and Boolean operations.

Solid primitives (block, cylinder, sphere, cone, torus) are combined by Boolean union, difference and intersection, or built by features (extrude, revolve, sweep, fillet).

## CAD/CAM/CAE/CAPP packages
- **CAD:** creation and documentation of geometry (AutoCAD, SolidWorks, CATIA, Creo, NX).
- **CAM:** tool-path generation, CNC code and machining simulation (Mastercam, Fusion CAM).
- **CAE:** finite element analysis, CFD, kinematics and optimisation (ANSYS, Abaqus, Nastran).
- **CAPP:** computer-aided process planning - converts design data into manufacturing sequences, routings and operation sheets.

## Hardware, interaction devices and design database
CAD hardware includes the CPU, GPU, memory, storage, high-resolution display and network. Input devices: keyboard, mouse, digitizer, light pen, trackball, joystick, touch screen, scanner; output devices: monitors, printers and plotters.

The **design database** stores geometry, attributes, assemblies, drawings, material data and revision history in one structured repository, so every application works from a consistent model.

## Graphic standards and data exchange formats
Graphic standards: GKS, PHIGS and OpenGL (and today Vulkan/DirectX). Exchange formats let different systems share data:
- **IGES** - older neutral format for curves and surfaces
- **STEP (ISO 10303)** - modern neutral format for solid models and product data
- **DXF** - drawing exchange, widely used with AutoCAD
- **STL** - triangulated surfaces for 3D printing
- **Parasolid / ACIS** - kernel formats

**Exam tip:** Remember which formats carry solids (STEP) and which are best for rapid prototyping (STL).

## Raster scan and random scan display systems
- **Raster scan:** the electron beam sweeps the screen row by row from a frame buffer; any shape is drawn as pixels. Cheap, supports filled areas and colour; needs a large refresh memory and anti-aliasing.
- **Random scan (vector/calligraphic):** the beam is directed straight to the endpoints of each line, drawing only the vectors; crisp lines, no frame buffer, but limited to line drawings and subject to flicker as complexity grows.

Modern flat panels (LCD, OLED) are inherently raster devices.

## Latest developments, PDM and PLM
Recent trends: cloud CAD, parametric and generative design, topology optimisation, additive-manufacturing-oriented design, digital twins, XR visualisation and AI assistants.

**PDM (Product Data Management)** controls CAD files, versions, approvals and workflows. **PLM (Product Lifecycle Management)** is broader: it manages all product information and processes from concept through design, manufacture, service and retirement, integrating CAD, PDM, ERP and MES.

## Quick self-check
1. Give two advantages of CAD over manual drafting. Answer: Faster editing and accurate, reusable 3D geometry linked to analysis and manufacturing.
2. What is the difference between raster and random scan displays? Answer: Raster scan draws pixel rows from a frame buffer; random scan draws only vector lines directly with the beam.
3. What does PLM manage? Answer: The whole product lifecycle, from concept and design through manufacturing, service and retirement.
