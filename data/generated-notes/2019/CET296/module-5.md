# Geographical Information Systems (CET296) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
GIS is applied wherever location matters. This module surveys the main application fields, walks through a typical site-selection workflow, and introduces web, mobile and open-source GIS that have made spatial tools widely accessible.

## Land records and urban planning
Land information systems maintain cadastral parcels, ownership and land use. Planners use GIS for zoning analysis, suitability mapping, infrastructure planning and public participation maps. A common workflow overlays constraints (flood zones, protected areas) with demands (schools, roads) to rank candidate sites.

## Utilities and infrastructure
Water, electricity, telecom and gas agencies maintain asset registers as spatial networks: pipes, lines, valves and meters with attributes such as diameter, age and material. GIS supports outage analysis, maintenance prioritisation and hydraulic modelling.

## Environment and disaster management
Environmental agencies map land cover change, monitor forests and wetlands, and model pollution dispersion. In disaster management, GIS supports hazard mapping (flood extent, landslide susceptibility), exposure analysis (population and buildings at risk), evacuation routing and post-event damage assessment.

## Transportation and logistics
Transport agencies store road networks with attributes such as surface, width and condition, perform shortest-path and fleet routing, analyse accident clusters, and publish transit maps. Logistics companies use geocoding and network analysis for delivery planning.

## Agriculture and health
Precision agriculture combines yield maps, soil data and remote sensing to guide irrigation and fertiliser use. Public health uses GIS to map disease clusters, plan clinic catchments and track vector habitats.

## Web, mobile and open-source GIS
Web GIS publishes map services (WMS, WFS, tile layers) through browsers; consumers include dashboards and location apps. Mobile GIS combines GNSS with offline maps for field data collection. Open-source stacks such as QGIS, PostGIS, GeoServer and Leaflet provide capable alternatives to commercial software, and cloud platforms allow large datasets to be shared.

## Worked example: selecting a landfill site
1. Define criteria: at least 1 km from settlements, outside flood zones, within 10 km of a major road, and on low-permeability soil.
2. Buffer settlements and roads; intersect with the flood and geology layers.
3. Rank the remaining polygons by area and ownership.
4. Field-verify shortlisted sites before deciding.

## Quick self-check
1. Name three fields that routinely use GIS. - Urban planning, utilities management and disaster management (also transport, agriculture, health).
2. What does WMS provide? - Web Map Service: a standard way to serve map images over the web.
3. Why field-verify GIS shortlists? - Desktop data may be outdated or at a coarse scale, so ground checks confirm suitability.
