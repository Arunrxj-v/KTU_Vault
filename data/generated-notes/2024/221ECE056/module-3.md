# Geoinformatics In Transportation Engineering (221ECE056) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module turns spatial data into transport intelligence. It covers vector analysis operations, network datasets and routing, spatial statistics, and the databases and standards that hold transport data together.

## Spatial analysis operations
- **Overlay** (intersection, union, clip) combines layers - e.g. flood zones with road links.
- **Proximity** analysis: buffers, nearest-neighbour, Thiessen polygons - e.g. households within 500 m of a bus stop.
- **Spatial joins** attach attributes by location - crashes to road segments.
- **Surface analysis**: slope, aspect and cost surfaces from DEMs.
- **Geocoding** converts addresses to coordinates; **reverse geocoding** does the opposite.

**Exam tip:** For an accessibility question, combine buffers with network distances rather than straight-line distance - explain why.

## Network analysis for transportation
A transport network is a graph: nodes (intersections, stops) and edges (links) with impedance (time, distance, cost).

- **Shortest path** (Dijkstra, A\*) finds minimum-cost routes.
- **Service area** analysis computes reachable zones within a time or distance.
- **Origin-destination cost matrices** support planning and logistics.
- **Vehicle routing problem (VRP)** optimises delivery fleets.
- **Closest facility** and **location-allocation** place depots, stations and emergency services.
- Network topology requirements: edges must connect at nodes, with one-way restrictions and turn penalties modelled.

**Exam tip:** Mention impedance and topology - routing results are only as good as the network's connectivity and attribute quality.

## Spatial statistics and hot-spot analysis
- Kernel density estimation maps crash or demand hot spots.
- Moran's I tests spatial autocorrelation (are values clustered, dispersed or random?).
- Getis-Ord Gi* identifies statistically significant hot and cold spots.
- Space-time cubes detect emerging clusters.

## Data management and standards
- Spatially enabled databases (PostGIS, Oracle Spatial, SpatiaLite) store geometry with attributes and indexes (R-tree).
- Interchange formats: Shapefile, GeoJSON, GML, KML, GeoPackage, and transport-specific GTFS for transit.
- Metadata and data quality matter: positional accuracy, completeness, currency, consistency.
- Open data platforms and web services (WMS, WFS, OGC standards) enable sharing.

## Quick self-check
1. What is network impedance? - The cost attribute (time, distance, toll) on an edge used by routing.
2. Which tool would you use to find all roads within 1 km of a school? - Buffer or network service-area analysis.
3. What does Moran's I indicate? - Whether nearby values are spatially autocorrelated (clustered or dispersed).
