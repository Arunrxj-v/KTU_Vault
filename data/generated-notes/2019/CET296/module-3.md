# Geographical Information Systems (CET296) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
GIS data comes from many sources and every source has errors. This module covers the main methods of capture, the kinds of error that creep in, and the routines - editing, topology checking, edge matching - that turn raw data into a trustworthy layer.

## Sources of spatial data
1. **Existing maps and records** - topographic sheets, cadastral plans and utility drawings; cheap but often out of date.
2. **Ground survey and GNSS** - precise coordinates for control points and features. GPS accuracy depends on satellite geometry and corrections; differential GNSS improves it to decimetres or better.
3. **Remote sensing** - satellite imagery and aerial photography give complete coverage, but interpretation or classification is needed to extract features.
4. **Digitising and scanning** - manual on-screen digitising, or scanning followed by raster-to-vector conversion.
5. **LiDAR and drones** - dense elevation data and high-resolution imagery.
6. **Crowdsourced and administrative data** - OpenStreetMap, government registers and field apps.

## Data quality dimensions
- **Positional accuracy** - how close coordinates are to reality.
- **Attribute accuracy** - correctness of values and labels.
- **Completeness** - whether all features and attributes are present.
- **Logical consistency** - valid geometry and topology rules.
- **Temporal accuracy** - currency of the data.
- **Lineage** - documentation of where the data came from.

## Errors and editing operations
Common errors include missing features, duplicate lines, overshoots and undershoots at junctions, slivers between polygons, incorrect labels and wrong coordinate systems. Editing tools include snapping, merging, splitting, rubber sheeting (local warping to fit control points), edge matching between adjacent tiles, and topology rule checks.

Error propagation matters: overlaying layers multiplies uncertainty, so a parcel boundary derived from a distorted scan may misstate area or ownership.

## Metadata and standards
Metadata records source, scale, projection, accuracy and responsible agency. In practice it is stored alongside the layer in a catalogue, using standards such as ISO 19115 or the FGDC content standard. Good metadata lets another user decide whether to trust a layer without contacting its author.

## Quick self-check
1. Which technique removes gaps and overlaps along the edge of adjacent map sheets? - Edge matching, backed by topology rules.
2. Name three data-quality dimensions. - Positional accuracy, attribute accuracy and completeness (also logical consistency, temporal accuracy).
3. Why does overlay analysis increase uncertainty? - Errors from every input layer combine, so the output is less certain than any single input.
