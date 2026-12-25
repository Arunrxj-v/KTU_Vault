# Geoinformatics In Transportation Engineering (221ECE056) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces geoinformatics - geographic information systems, remote sensing and global navigation satellite systems - and the spatial data models that represent transport networks and their surroundings.

## Geoinformatics and GIS concepts
Geoinformatics is the science of acquiring, storing, analysing and visualising spatially referenced information. A **geographic information system (GIS)** is software for capturing, managing, analysing and presenting such data.

- GIS links **location** with **attribute** data - a road segment has a geometry plus lanes, surface, speed, condition.
- Five components: hardware, software, data, people and methods.
- Functions: data capture, storage, query, analysis (overlay, proximity, network), visualisation and output.
- In transport, GIS is the backbone of road inventories, crash mapping, routing, transit planning and asset management.

**Exam tip:** Define GIS as "location + attribute + analysis", not just "map-making software".

## Spatial data models
- **Vector** model: points (signals, stops), lines (road links, rail), polygons (zones, land parcels) stored with attributes in a database - precise geometry, ideal for networks.
- **Raster** model: a grid of cells with values (elevation, land cover, satellite imagery) - good for continuous surfaces and remote sensing.
- **TIN** (triangulated irregular network) represents terrain from irregular points.
- Databases may be relational with geometry types, or spatial extensions such as PostGIS.

**Exam tip:** Be ready to say when vector is preferred to raster - discrete objects and network topology versus continuous fields.

## Coordinate systems, projections and scale
- **Geographic coordinates** (latitude/longitude) are angular; **projected coordinates** (e.g. UTM, State Plane) are planar metric coordinates.
- Map projections distort area, shape, distance or direction - choose according to the measurement you need.
- **Scale** determines detail: 1:1000 for road design, 1:50,000 for regional planning.
- Datums and ellipsoids (WGS84) tie coordinates to the Earth; mixing them silently is a classic source of 100 m errors.

**Exam tip:** Remember that network length calculations must use a projected CRS in metres, not degrees.

## Quick self-check
1. What is the difference between vector and raster data? - Vector stores discrete features as points/lines/polygons; raster stores continuous values in a cell grid.
2. Why does projection matter for measuring road length? - Lat/long units are angular; a metric projection is needed for distances.
3. Name three transport uses of GIS. - Road inventory, crash mapping, route planning.
