# Quantity Surveying and Valuation (CET402) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers detailed estimating for an RCC single-storeyed building using the centre-line and short-wall/long-wall methods, BOQ and material quantity calculations, bar bending schedules, road, sanitary and water supply estimation, and an introduction to quantity surveying software.

## Detailed estimate and measurement methods
- **Detailed estimate:** item-wise measurement of a building from drawings, multiplied by rates, with abstract and total.
- **Centre-line method:**
  - Total centre-line length `= 2(L + B) - 4 × (half wall width)` for a rectangular building (or sum of each wall's centre-line length, correcting for corners).
  - Quantity = centre-line length × width × depth, applied uniformly to walls.
  - Best for walls of the same thickness and where junctions are many.
- **Short wall - long wall method:**
  - Long walls run along the length; **long wall length = centre-to-centre length + half width at each end** (i.e., c/c + one full width for two ends).
  - Short walls run across; **short wall length = centre-to-centre length − half width at each end** (i.e., c/c − one full width).
  - Measure separately and sum; this method reflects the actual junctions.
- For multi-room buildings, count each wall segment and apply the corrections at junctions.

**Exam tip:** Check that the two methods give the same total volume - it proves your corrections are right.

## BOQ, material quantities and BBS
- **BOQ preparation:** item description, unit, quantity, rate, amount; group under headings (earthwork, concrete, masonry, steel, finishing); include contingencies and grand total.
- **Material quantity calculation:** cement, sand and coarse aggregate from concrete volumes (dry-volume factor), bricks and mortar from masonry, and steel from the bar schedule. Example: for `V` m³ of 1:1.5:3 concrete, dry volume = `1.52 V` → cement = `1.52V/5.5` m³, sand = `1.5 × 1.52V/5.5`, aggregate = `3 × 1.52V/5.5`.
- **Bar Bending Schedule (BBS):** tabulates bar mark, diameter, shape, number, cutting length and weight.
  - **Cutting length** = clear length + hooks − bend deductions.
  - Standard hook (180°) allowance = `9d` each end; 45° bend deduction = `1d`, 90° bend = `2d`, 135° = `3d`, 180° = `4d` (per bend, d = bar diameter).
  - **Weight** `= (π d²/4) × L × 7850 kg/m³`, conveniently `d²/162 kg/m` for `d` in mm.
  - Prepare BBS for beams, slabs, column footings and retaining walls.

## Road, sanitary and water supply estimation
- **Road estimation:** from the longitudinal section and cross sections, compute earthwork by the mean-area or prismoidal method: `V = (A1 + A2)/2 × L` (mean area) or `V = L/6 × (A1 + 4Am + A2)` (prismoidal). Metalled road items: excavation, subgrade, soling, WMM, bituminous layers, kerbs.
- **Sanitary and water supply works (concept only):** water tank, septic tank, manhole - identify items of work, general specification and unit of measurement (concrete m³, pipes m, brickwork m³, excavation m³).
- **Software tools:** AutoCAD takeoff, MS Excel templates, QS software (e.g., CostX, Cubit) for measurement, BOQ and estimation; they reduce arithmetic errors but depend on correct inputs.

**Exam tip:** Keep the unit of steel as kg and remember d²/162 - it saves time in every BBS question.

## Quick self-check
1. Long-wall length formula? — Centre-to-centre length + one full wall width.
2. What is the cutting-length correction for a 90° bend? — Deduct 2d.
3. Weight of a 12 mm bar per metre? — 12²/162 ≈ 0.89 kg/m.

