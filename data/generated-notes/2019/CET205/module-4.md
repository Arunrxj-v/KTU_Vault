# Surveying & Geomatics (CET205) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers remote sensing and GIS: the electromagnetic spectrum, energy interactions, sensors and resolution, then GIS components, operations, map projections, coordinate systems and raster/vector data.

## Remote sensing: definition and the electromagnetic spectrum
- Remote sensing acquires information about objects without physical contact, using electromagnetic radiation.
- The spectrum runs from gamma and X-rays through ultraviolet, visible (0.4-0.7 micrometre), infrared (reflected and thermal), microwave and radio waves.
- Energy sources are the sun (passive sensing) or the sensor itself (active sensing, such as radar).

## Energy interactions with the atmosphere and earth surface
- Atmosphere: absorption, scattering and transmission; atmospheric windows in the visible, infrared and microwave allow observation.
- Earth surface: reflection, absorption and emission.
- Spectral reflectance differs with material, moisture and structure:
  - Vegetation: chlorophyll absorbs red, while cell structure reflects strongly in the near infrared.
  - Soil: reflectance generally increases with wavelength and decreases with moisture.
  - Water: low reflectance in the near and short-wave infrared, so it appears dark.
**Exam tip:** The vegetation spectral curve (red dip, NIR peak) is a classic question.

## Sensors, resolution and multispectral scanning
- **Active** sensors (radar, LiDAR) supply their own energy; **passive** sensors (optical, thermal) use natural radiation.
- **Resolutions**: spatial (pixel size), spectral (number and width of bands), radiometric (bit depth) and temporal (revisit period).
- **Multispectral scanning**: across-track (whiskbroom) and along-track (pushbroom) scanners.

## GIS components and operations
- Components: hardware, software, data, people and methods.
- Operations: data input and editing, storage and management, query, overlay, buffering, network analysis, interpolation, visualisation and output.
- GIS links spatial features with attribute information.

## Map projections and coordinate systems
- A map projection transforms the curved earth onto a plane; types include cylindrical, conic and azimuthal, with properties such as conformal, equal-area or equidistant.
- Coordinate systems: geographic (latitude and longitude on an ellipsoid) versus projected (UTM and local grids in metres).
- Datums (for example WGS84 or local datums) define the reference and must be transformed correctly.

## Data types and representation
- Spatial versus attribute data.
- **Raster**: a grid of cells, good for continuous surfaces and imagery; resolution affects storage and detail.
- **Vector**: points, lines and polygons, good for discrete features and topology.
- The choice depends on the phenomenon, the analysis and the scale.

## Quick self-check
1. Why does vegetation appear bright in near-infrared images? Answer: cell structure reflects NIR strongly.
2. What are the four types of resolution? Answer: spatial, spectral, radiometric and temporal.
3. When is raster preferred to vector? Answer: for continuous data such as elevation or imagery.
