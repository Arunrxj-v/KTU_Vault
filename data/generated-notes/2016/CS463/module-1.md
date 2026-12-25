# Digital Image Processing (CS463) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module establishes what a digital image is, how it is captured and stored, and how it can be described statistically and visually. It also surveys the data structures used later for image analysis, from simple matrices to quadtrees and pyramids.

## Image representation and digitisation
A digital image is a 2D array of picture elements (pixels), each holding an intensity or colour value. An analogue image $f(x,y)$ is converted into digital form by:
- **Sampling:** measuring the image at discrete grid points. The sampling interval determines spatial resolution; too coarse a grid loses detail and causes aliasing.
- **Quantisation:** rounding each sample to a finite set of levels, usually 8 bits (0-255) per channel. Fewer levels cause false contouring.

The result is a matrix $f(r,c)$ of size $M \times N$. Spatial resolution and grey-level resolution together determine image quality and storage size ($M \times N \times k$ bits for $k$ bits per pixel).

## Digital image properties
- **Metric properties:** distance, area, perimeter and shape descriptors defined on the pixel grid. Common distances are Euclidean $\sqrt{dx^2+dy^2}$, city-block $|dx|+|dy|$ and chessboard $\max(|dx|,|dy|)$.
- **Topological properties:** neighbour relations and connectivity that survive stretching but not tearing. 4-neighbourhood, 8-neighbourhood, the Jordan curve property (a simple closed curve separates the plane), holes and connected components.
- **Histogram:** $h(g)$ = number of pixels with grey level $g$; it summarises contrast, brightness and dynamic range. A flat wide histogram usually means good contrast.
- **Entropy:** average information per pixel, $H = -\sum_g p(g)\log_2 p(g)$ bits. It measures texture/complexity and sets a limit for lossless compression.
- **Visual perception:** the eye is more sensitive to brightness changes than absolute brightness; Mach bands, simultaneous contrast and Weber's law show that perception is relative.
- **Image quality** is judged by contrast, sharpness, noise and artefacts; **noise** may be Gaussian (sensor), impulse/salt-and-pepper, or periodic.

**Exam tip:** Histogram equalisation is just a cumulative-distribution remapping; be able to sketch before/after histograms.

## Colour images
- **Physics of colour:** light is an electromagnetic spectrum; objects reflect or emit wavelengths, and colour is the spectral power distribution reaching the eye.
- **Colour perceived by humans:** three cone types (L, M, S) give trichromacy; colour has hue, saturation and lightness. Metamerism means different spectra can look identical.
- **Colour spaces:** RGB (additive, displays), CMY/CMYK (subtractive, printing), HSV/HSI (intuitive for segmentation), and YCbCr (luma-chroma, used in compression).
- **Colour constancy:** the visual system discounts the illuminant so an object keeps its perceived colour under different lighting; colour images are often processed in a perceptual space for this reason.

## Data structures for image analysis
- **Levels of representation:** iconic (image-like: the original, smoothed or segmented image) versus symbolic (descriptions such as regions, graphs or feature lists).
- **Traditional structures:** matrices (the raw image), chains (Freeman chain code of a boundary as 8 directions), and runs.
- **Topological/relational structures:** graphs and region adjacency graphs recording which regions touch.
- **Hierarchical structures:** pyramids (repeatedly reduced-resolution copies) and quadtrees.
- **Quadtrees:** recursively split a square into four quadrants until each block is homogeneous; efficient for binary or segmented images but sensitive to shift.
- **Other pyramidal structures:** Gaussian and Laplacian pyramids for multi-scale analysis.

**Exam tip:** Chain codes and quadtrees are the two data structures most often asked for a small worked example.

## Quick self-check
1. **What are the two stages of image digitisation?** Sampling in space and quantisation of amplitude.
2. **What does histogram entropy measure?** The average information per pixel; it is maximal for a uniform distribution.
3. **Why is a quadtree useful?** It compresses homogeneous regions by recursive splitting, though it depends on the grid alignment.
