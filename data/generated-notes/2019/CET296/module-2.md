# Geographical Information Systems (CET296) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Behind every map in a GIS lies a data model: a way of encoding geometry, attributes and their relationships in a computer. This module compares vector and raster structures, explains topology and relational attribute management, and introduces the metadata that makes spatial datasets usable by others.

## Vector data structures
- The **spaghetti model** stores each feature independently as a list of coordinates. It is simple but duplicates shared boundaries and cannot answer "what is adjacent to what" efficiently.
- The **topological model** stores arcs and nodes once, so common boundaries are shared. Topology supports adjacency, connectivity and polygon definition, and is essential for network analysis and data-quality checks.
- Common formats include the shapefile (one geometry type per file plus an attribute table), GeoJSON (text-based and web friendly), KML (presentation oriented) and spatial databases such as PostGIS.

## Raster data structures
A raster is a regular grid of cells. Simple cell-by-cell encoding stores every value; **run-length encoding** compresses rows of identical values; **quadtrees** subdivide the image into blocks of uniform value. Raster is ideal for continuous fields (elevation, temperature) and imagery, and its resolution determines both detail and file size.

## Topology and spatial relationships
Topology defines relationships such as adjacency (sharing a boundary), connectivity (sharing a node) and containment (being inside). It prevents slivers and gaps, allows rules such as "parcel polygons must not overlap", and enables network routing. Building topology is a standard cleaning step after digitising.

## Attribute data and relational databases
Non-spatial attributes are held in tables managed by a relational database management system (RDBMS). Each row is a record, each column an attribute, and a primary key links the table to geometry. SQL lets users select, join and summarise, and normalisation avoids duplication. Joining a parcel table with an ownership table, for example, produces all parcels owned by one person.

## Metadata
Metadata is "data about data": source, date, projection, accuracy, owner and use restrictions. Standards such as ISO 19115 record it consistently so that others can judge whether a dataset is fit for their purpose.

## Quick self-check
1. Why does the topological model use less storage for shared boundaries than the spaghetti model? - Each shared arc is stored once instead of being duplicated for every polygon.
2. Which raster compression scheme subdivides an image into uniform blocks? - Quadtree encoding.
3. What is metadata used for? - Describing a dataset's source, accuracy, projection and restrictions so users can judge its fitness.
