# Geographical Information Systems (CET296) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Spatial analysis is where a GIS earns its value: layers are queried, combined and measured to produce new information. This module surveys the standard vector, raster, terrain, network and interpolation operations and the situations each is suited to.

## Queries and measurement
Attribute queries select features by their table values (for example parcels with area > 1000 m²). Spatial queries select by relationship: point-in-polygon, intersects, within, contains. Measurement tools compute length, area, perimeter and centroid, and calculate new attributes from existing ones.

## Vector analysis
- **Buffer** creates polygons at a fixed distance around features - useful for protected zones or service catchments.
- **Overlay** combines layers: union keeps everything, intersection keeps only overlapping parts, clip cuts one layer by the boundary of another, identity keeps all of the first plus matching parts of the second.
- **Dissolve** merges adjacent features with the same attribute value, simplifying boundaries.
- **Spatial join** transfers attributes from one layer to another based on location.
- **Thiessen (Voronoi) polygons** divide space among points - for example rainfall regions around gauges.

## Raster analysis
Map algebra treats rasters as mathematical variables: add, subtract, threshold and combine layers. Reclassification converts values into classes (for example slope into suitability scores). Operations can be local (cell by cell), neighbourhood (focal statistics, slope), or zonal (statistics within polygons). Cost-distance combines a friction surface with source cells to find least-cost paths.

## Terrain analysis
From a digital elevation model you can derive slope, aspect, hillshade, contours and watersheds. A viewshed shows which cells are visible from a viewpoint - useful for tower siting. TINs represent terrain as triangles with nodes of explicit elevation.

## Network analysis
Networks of connected lines support shortest-path routing, service-area (drive-time) polygons, closest-facility searches and vehicle routing. Turn restrictions, one-way streets and impedance (time, distance, cost) determine the result.

## Interpolation
Interpolation estimates values at unsampled locations from sample points:
- **IDW** weights nearby points more heavily - simple but produces bull's-eyes.
- **Kriging** is a geostatistical method that models spatial correlation and gives an error surface - powerful but needs careful variogram fitting.
- **Spline** produces smooth surfaces through points.
- **TIN** builds a triangulated surface from points - fast and exact at the points.

## Quick self-check
1. Which overlay operation keeps only the area common to both input layers? - Intersection.
2. What does a cost-distance analysis require besides source cells? - A friction or cost surface representing effort per cell.
3. Give one advantage of kriging over IDW. - Kriging models spatial correlation and provides an estimate of error, while IDW only weights by distance.
