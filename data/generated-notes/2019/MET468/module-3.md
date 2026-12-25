# Additive Manufacturing (MET468) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
Before a part is built, the CAD model must be converted, repaired, sliced and given a tool path. This module covers the data pipeline, the limitations of STL, newer formats and the role of slicing software.

## The AM Data Pipeline
**Definition.** The sequence from design to machine instructions.
- CAD model → tessellation (STL) → repair → orientation and supports → slicing → tool path (G-code) → build.
- Each step loses or adds information; errors at the start propagate to the part.
- Digitisation techniques (3D scanning, CT, photogrammetry) can create the starting model from a physical object.
**Past KTU question:** Explain the digitization techniques used in additive manufacturing.
**Exam tip:** Digitisation is reverse engineering: scan → point cloud → mesh → CAD.

## STL Format and Its Limitations
**Definition.** STL represents a surface as triangles with outward normals ("tessellated" model).
- No units, colours, materials or topology: only geometry.
- Errors: holes, flipped normals, self-intersections, non-manifold edges.
- Resolution trade-off: more triangles give a better surface but bigger files.
- Consequence of invalid tessellated models: failed slicing, wrong tool paths, build errors.
**Past KTU question:** What is an STL file; what are the limitations of the STL file; explain the consequence of building invalid tessellated models.
**Exam tip:** List at least four limitations - units, single material, no colour, no topology, approximation error.

## Model Repair and Translators
- Translators convert between CAD and AM formats (STL, IGES, STEP, AMF, 3MF).
- Repair tools fix holes, normals and intersections.
- Newer formats (AMF, 3MF) add units, materials, colours, lattices and metadata, overcoming STL's limits.
**Past KTU question:** Explain any two translators used in place of STL; what are the newly proposed data formats in AM and what is their merit over STL?
**Exam tip:** AMF (additive manufacturing format) and 3MF are the expected answers.

## Slicing
**Definition.** Slicing cuts the tessellated model into thin 2D layers and generates contours for each layer.
- Parameters: layer thickness, infill density, walls, supports.
- Slicing software examples: Cura, PrusaSlicer, Slic3r, Magics.
- Thin layers improve finish and cost build time; thick layers build faster but rougher.
**Past KTU question:** Explain the process of slicing in additive manufacturing; list any two slicing software.
**Exam tip:** Sketch the plane cutting the model and the resulting contour.

## Tool Path Generation
**Definition.** The path the nozzle or laser follows for each layer: perimeter, infill and travel moves.
- Strategies: contour, zig-zag, honeycomb, support fill.
- Parameters: speed, flow, retraction, spacing, scan order.
- Limitations: support generation, overhangs, collision avoidance, and computation time.
**Past KTU question:** Write a note on tool path generation; what are the limitations of tool path generation?
**Exam tip:** Link tool path to defects: gaps, over-extrusion, warping.

## Model Reconstruction
**Definition.** Rebuilding a usable solid model from scanned or defective data.
- Steps: point-cloud acquisition → noise filtering → registration → surface fitting → solid reconstruction.
- Mesh-to-CAD conversion is needed for parametric editing.
- Accuracy depends on scan resolution and registration error.
**Past KTU question:** Explain the key aspects of model reconstruction in additive manufacturing.
**Exam tip:** Mention reverse engineering and medical uses (CT scans to implants).

## Quick self-check
1. What geometry does STL store? → A triangulated surface with normals, no units or materials.
2. Name two STL alternatives. → AMF and 3MF.
3. What does slicing produce? → 2D layer contours used to generate tool paths.
