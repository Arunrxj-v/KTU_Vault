# Geographical Information Systems (CET296) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
A geographic information system (GIS) is a computer-based framework for capturing, storing, managing, analysing and displaying spatially referenced data. It combines database technology with cartography to answer questions about location, pattern and relationship. This module introduces the basic ideas, components and data structures that the rest of the subject builds on.

## What is GIS?
A GIS is an organised collection of hardware, software, geographic data, people and procedures that turns location-based records into useful information.

- Geography adds the "where" to ordinary database records: every object carries coordinates or an address that links it to the earth's surface.
- GIS differs from a plain mapping program because it can query, combine and analyse layers rather than only draw them.
- Typical questions answered: where is something, where does a condition hold, what has changed, what is the best route, and what happens if a trend continues.
- A GIS is decision support, not a decision-maker; interpretation still needs the user.

**Exam tip:** Define GIS through its five components and its analytical capability, not as "computer mapping".

## Components of a GIS
1. **Hardware** - workstations, servers, GPS receivers, scanners and plotters.
2. **Software** - tools for input, editing, storage, analysis and output.
3. **Data** - the most expensive part: maps, satellite images, survey records and tables.
4. **People** - operators, analysts, managers and end users.
5. **Methods and procedures** - standards, workflows and institutional rules that keep data consistent.

## Spatial data: features and attributes
Spatial data describes objects with geometry (point, line or area) plus non-spatial attributes stored in tables. Points represent wells or poles, lines represent roads or rivers, and polygons represent land parcels or administrative boundaries. Attribute tables are linked to geometry by an identifier, which enables queries, classification and symbolisation.

## Vector and raster models
- **Vector:** stores each feature explicitly as coordinates. It is compact for well-defined boundaries, supports topology, and suits cadastral and network data, though overlay operations can be slower.
- **Raster:** stores a grid of cells, each with a value such as elevation, reflectance or land cover. It is simple for continuous surfaces and image data; resolution controls accuracy and storage size.
- The choice depends on the phenomenon: administrative borders are naturally vector, terrain and satellite imagery naturally raster. Many projects convert between the two.

## Coordinate systems and projections
Locations need a datum (a model of the earth), a coordinate system (geographic latitude/longitude or projected x/y metres) and a projection that flattens the curved surface onto a plane. Every projection distorts shape, area, distance or direction somewhere, so you choose one that preserves the property that matters for the task. Mixing layers with different coordinate systems is a classic source of errors.

## Quick self-check
1. Name the five components of a GIS. - Hardware, software, data, people and methods.
2. Give one advantage of the vector model over the raster model. - Exact boundaries and compact storage with topology for network and cadastral data.
3. Why must all layers in a project share one coordinate system? - Otherwise features are misaligned and distances and overlays are wrong.
