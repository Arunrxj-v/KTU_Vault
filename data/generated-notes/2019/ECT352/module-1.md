# DIGITAL IMAGE PROCESSING (ECT352) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module lays the mathematical and perceptual foundation for image processing. It covers how an image is represented as a discrete array, the relationships between neighbouring pixels, the elements of a digital image processing system, and human visual perception including how a camera forms an image. Colour models, sampling, quantization and the matrix concepts (Toeplitz, circulant) that appear in transform analysis complete the module.

## Image Representation
A digital image is a 2-D function f(x, y) that has been sampled and quantized:

- f(x,y) gives the intensity at row x, column y - an M×N matrix of discrete values.
- Gray-scale is typically 0-255 (8 bits); colour uses RGB triplets or indexed palettes.
- Bit depth sets the intensity resolution; the pixel count sets the spatial resolution.
- Storing the image as a matrix lets us apply matrix algebra and transforms.

## Basic Relationship Between Pixels
- **4-neighbours** N4(p): up, down, left, right.
- **Diagonal neighbours** ND(p); **8-neighbours** N8(p) = N4 ∪ ND.
- **Adjacency** for a set of grey values V (e.g. V = {1}): p and q are adjacent if q ∈ N(p) and f(q), f(p) ∈ V.
- **Connectivity**, **regions** and **boundaries** follow from adjacency; connected-component labelling groups pixels.
- **Distance measures:**
  - Euclidean: De = √((x−u)² + (y−v)²)
  - City-block: D4 = |x−u| + |y−v|
  - Chessboard: D8 = max(|x−u|, |y−v|)

**Exam tip:** Be ready to compute D4, D8 and De between two points, and to define adjacency for a given V.

## Elements of a DIP System
1. **Image acquisition** - sensor, lens, digitizer.
2. **Image preprocessing** - filtering, normalization, enhancement.
3. **Segmentation / feature extraction** - regions, edges, corners.
4. **Recognition / classification** - decision making.
5. **Display, storage and communication.**

Typical tools: MATLAB Image Processing Toolbox, Python OpenCV/scikit-image/NumPy.

## Elements of Visual Perception and the Simple Image Formation Model
- The human eye: cornea, lens (focusing) and retina with rods (dim light, monochrome) and cones (colour, acuity), plus the optic nerve.
- Brightness adaptation and contrast sensitivity: perception is logarithmic and relative. Mach bands (edges that appear over- and under-sharpened) show that perception is not a faithful sensor.
- Simple image formation model: the intensity at a point is f(x,y) = i(x,y)·r(x,y), where i is illumination (0 < i < ∞) and r is reflectance (0 < r < 1).

## Digital Camera Working Principles
- The lens focuses light onto a sensor (CCD or CMOS).
- CCD shifts charge to an output amplifier; CMOS has a transistor amplifier per pixel, with lower power, lower cost and higher integration - the modern standard.
- A **Bayer mosaic** filter makes each pixel see red, green or blue, and demosaicing interpolates the missing values.
- Shutter, aperture and gain control exposure; the analog signal is amplified and digitized by an ADC.
- Colour calibration (white balance), gamma correction and compression follow.

## Brightness, Contrast, Hue, Saturation
- **Brightness:** the overall intensity level.
- **Contrast:** the range or spread of intensities - the difference between light and dark.
- **Hue:** the dominant wavelength - the "colour name".
- **Saturation:** purity - how far the colour is from grey.

## Colour Image Fundamentals - RGB, CMY, HSI
- **RGB:** additive primaries for displays; convenient, but not perceptually uniform (colour distances are not intuitive).
- **CMY(K):** subtractive primaries for printing (cyan, magenta, yellow + black), with CMY = 1 − RGB.
- **HSI (hue, saturation, intensity):** separates chromatic information from brightness - very useful for colour-based segmentation.
  From RGB: θ = arccos{½[(R−G) + (R−B)] / √((R−G)² + (R−B)(G−B))}; H = θ if B ≤ G, else 360° − θ; S = 1 − 3 min(R,G,B)/(R+G+B); I = (R+G+B)/3.

**Exam tip:** A standard question asks you to convert a given RGB triple to HSI or to explain why HSI is preferred for colour-based segmentation.

## 2D Sampling and Quantization
- **Sampling:** discretizing the spatial coordinates according to the sensor grid; below the Nyquist rate it aliases (moiré patterns), so anti-aliasing filters precede sampling.
- **Quantization:** discretizing amplitude into levels, uniformly or non-uniformly; coarse quantization produces false contouring.
- Both determine storage size and fidelity: bits = M·N·k for k bits per pixel.

## Review of Matrix Theory - Toeplitz, Circulant and Block Matrices
- **Toeplitz matrix:** constant along each diagonal (aij = ai−j).
- **Circulant matrix:** a special Toeplitz matrix where each row is a cyclic shift of the previous one - diagonalized by the DFT, which is why circular convolution becomes multiplication in the frequency domain.
- **Block matrix:** partitioned into sub-matrices. Image blur matrices are *block-Toeplitz with Toeplitz blocks*, a structure exploited by fast restoration algorithms.

**Exam tip:** Relate circulant matrices to DFT diagonalization - it is the theoretical reason convolution is multiplication in the transform domain.

## Quick self-check
1. *Compute D4 and D8 between (1,1) and (3,4).* - D4 = |1−3| + |1−4| = 5; D8 = max(2,3) = 3.
2. *What is quantization?* - Mapping continuous intensity values onto a finite set of levels.
3. *Why is HSI useful?* - It separates hue and saturation from brightness, so algorithms can work on colour independently of illumination.
