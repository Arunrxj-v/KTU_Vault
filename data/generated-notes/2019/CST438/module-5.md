# Image Processing Technique (CST438) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Morphological operations reshape images using a structuring element. Description then measures what remains: boundaries, shapes, and regions.

## Erosion and dilation
For a set A and structuring element B:

- **Erosion:** A ⊖ B = {z | B_z ⊆ A} - shrinks objects and removes small protrusions.
- **Dilation:** A ⊕ B = {z | B̂_z ∩ A ≠ ∅} - grows objects and fills small holes.

Mini-example: A is a 3x3 square of foreground pixels and B is a plus-shaped element. Erosion leaves only the centre pixel; dilation expands the square by one pixel in the plus directions.

**Past KTU question:** Define erosion and dilation. For a given image and kernel, find the result of applying dilation and erosion.

**Exam tip:** Show the structuring element placed at every pixel with the set condition - examiners look for reasoning, not only the output.

## Opening and closing
- **Opening:** A ∘ B = (A ⊖ B) ⊕ B - removes small objects and noise, smooths contours.
- **Closing:** A • B = (A ⊕ B) ⊖ B - fills small holes and gaps.

Opening is idempotent and anti-extensive; closing is idempotent and extensive.

**Past KTU question:** Describe the opening and closing operations in image processing.

## Hit-or-miss transformation
The hit-or-miss transform finds a specific shape, matching both foreground and background:

A ⊛ B = (A ⊖ B₁) ∩ (Aᶜ ⊖ B₂),

where B = (B₁, B₂): B₁ matches the shape and B₂ matches the background. Applications include corner detection, thinning, and pattern location.

**Past KTU question:** Explain the hit or miss transformation and write any one application.

## Boundary descriptors
Boundary descriptors characterise the outline of a region. Three common ones:

- **Chain code:** direction codes along the boundary; compact and translation-invariant when normalised.
- **Fourier descriptors:** the boundary as a complex sequence s(k) = x(k) + jy(k); low-frequency DFT coefficients capture shape.
- **Shape numbers / curvature:** differences of chain-code directions, describing corners and convexity.

**Past KTU question:** Write about any three boundary descriptors in image processing.

## Moore boundary tracking
Moore boundary following traces the outer boundary of a binary region.

1. Scan from the top-left until a foreground pixel is found; mark it as the start.
2. Starting from the background neighbour found during the scan, examine 8-neighbours clockwise.
3. Move to the first foreground neighbour found and record it.
4. Stop when the start pixel is reached again in the same entry direction.

A Jacob's stopping criterion avoids problems with single-pixel-wide regions and re-tracing.

**Past KTU question:** Explain the Moore boundary tracking (boundary-following) algorithm for boundary representation.

## Regional descriptors
Regional descriptors describe region interiors: area, perimeter, compactness (perimeter²/area), centroid, eccentricity, texture statistics, and invariant moments for shape recognition.

**Past KTU question:** Explain various regional descriptors in image processing.

## Quick self-check
1. Which operation removes small isolated objects? - Opening.
2. What does dilation do to small holes? - Fills them.
3. Which boundary descriptor is translation-invariant after normalisation? - Chain code.
