# SURVEYING & GEOMATICS (PBCET304) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Module 4 introduces remote sensing and GIS: energy interactions with the atmosphere and surface, sensor types and resolutions, and how geographic data is organized, analysed and represented.
## Remote sensing: definition and the electromagnetic spectrum
**Remote sensing** acquires information about objects without physical contact, usually by measuring electromagnetic radiation.
- Platforms: satellites, aircraft, drones, ground instruments.
- The spectrum spans ultraviolet, visible (0.4-0.7 µm), infrared, microwave and radio waves.
- Most remote sensing uses reflected visible/NIR/SWIR, emitted thermal infrared or microwave energy.
## Energy interactions with the atmosphere
- **Scattering** (Rayleigh, Mie, non-selective) redirects radiation; the blue sky is Rayleigh scattering.
- **Absorption** by ozone, water vapour and carbon dioxide removes certain wavelengths.
- Wavelength ranges that pass through are **atmospheric windows** (visible, near-IR, thermal IR, microwave).
**Exam tip:** Choose sensor bands inside atmospheric windows.
## Energy interactions with earth surface features; spectral reflectance
Incoming energy is reflected, absorbed or transmitted: E = R + A + T.
- **Vegetation:** pigments absorb blue and red, green is reflected, and near-infrared reflectance is very high ("red edge").
- **Soil:** reflectance generally rises with wavelength, modified by moisture and organic matter.
- **Water:** low visible reflectance and almost none in NIR; turbidity and algae raise it.
A **spectral reflectance curve** plots reflectance against wavelength and fingerprints each feature.
## Classification of sensors
- **Passive sensors** record available radiation: cameras, multispectral scanners, radiometers, spectrometers.
- **Active sensors** emit energy and measure the return: radar (SAR), LiDAR, sonar.
Sensors may also be imaging/non-imaging or optical/microwave.
## Resolution
- **Spatial:** smallest distinguishable feature, i.e. ground pixel size.
- **Spectral:** number and width of bands.
- **Radiometric:** sensitivity to intensity differences (bits per pixel).
- **Temporal:** repeat interval between coverages.
**Exam tip:** "High resolution" must be qualified - say which type.
## Multispectral scanning: along-track and across-track
A **multispectral scanner** records several bands at once.
- **Across-track (whiskbroom):** a rotating mirror scans side to side across the flight path as the platform moves forward.
- **Along-track (pushbroom):** a linear detector array views one line continuously, giving better geometric fidelity.
Dispersion or filters separate the bands.
## GIS: components and operations
A **Geographic Information System** captures, stores, analyses and displays spatially referenced data.
- **Components:** hardware, software, data, people and methods.
- **Operations:** input and editing, storage and management, query and analysis (overlay, buffer, proximity, network), and output/visualization.
**Exam tip:** Data and people are usually quoted as the most important components.
## Map projections and methods
A **projection** transforms the spherical earth onto a flat map, distorting shape, area, distance or direction.
- **Conical:** a cone on the globe; suited to mid-latitude east-west extents (e.g. Lambert conformal conic).
- **Cylindrical:** a cylinder around the globe; Mercator preserves shape but exaggerates polar areas.
- **Azimuthal/planar:** a plane tangent to the globe; used for polar regions.
Projections may be conformal, equal-area or equidistant.
## Coordinate systems: geographic and projected
- **Geographic:** latitude and longitude in degrees on a datum; global but awkward for distances.
- **Projected:** eastings and northings in metres on a chosen projection and datum, e.g. UTM zones.
Match datums before combining sources.
## Data types: spatial and attribute
- **Spatial data** records location and geometry: points, lines, polygons.
- **Attribute data** records characteristics of those entities in tables linked by identifiers.
Geometry answers "where"; attributes answer "what".
## Raster and vector data representation
- **Raster:** a grid of cells each holding a value; ideal for continuous data (elevation, imagery, land cover), simple overlay, but fixed resolution and larger storage.
- **Vector:** points, lines and polygons stored as coordinates; compact for discrete features, precise boundaries, supports topology, but overlay is more complex.
**Exam tip:** Raster suits continuous surfaces and imagery; vector suits cadastral and network data.
## Quick self-check
1. Why is vegetation bright in the near-infrared? - Leaf structure scatters NIR strongly while pigments absorb visible light.
2. Which sensor type works at night? - Active sensors, which supply their own energy.
3. How do spatial and attribute data differ? - Spatial gives location and geometry; attribute gives descriptive characteristics.
