# Digital Image Processing & Machine Vision (MRT304) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

An image is a two-dimensional function of intensity, digitised into a finite array of picture elements. This module covers the fundamental stages of image processing, pixel neighbourhood relations, sampling and quantisation, and the transforms and geometric operations that later modules build on.

## Fundamental steps in image processing

A standard block diagram is: **image acquisition -> preprocessing -> enhancement -> restoration -> segmentation -> representation and description -> compression -> morphological processing -> recognition**, with a **knowledge base** feeding every stage. Acquisition converts a physical scene into a digital image; preprocessing removes obvious defects; enhancement improves appearance for a human; restoration uses a degradation model; segmentation splits the image into objects; description extracts features; recognition classifies them.

**Past KTU question:** Explain the fundamental steps in image processing with a block diagram.

## Pixels, neighbours and connectivity

For a pixel at `p = (x, y)`:

- **4-neighbours** `N4(p)`: `(x±1, y)` and `(x, y±1)`.
- **Diagonal neighbours** `ND(p)`: `(x±1, y±1)`.
- **8-neighbours** `N8(p) = N4(p) ∪ ND(p)`.

Two pixels are **adjacent** if they are neighbours; they are **connected** if adjacent and their intensities satisfy a similarity criterion. Connectivity defines regions, boundaries and the components that segmentation tries to recover.

**Past KTU question:** Define neighbours of a pixel.

## Sampling and quantisation

**Sampling** digitises the spatial coordinates; **quantisation** digitises the amplitude. If an image has `M x N` samples and `L = 2^k` grey levels, the storage is `M*N*k` bits. Reducing the sampling grid produces blocky spatial resolution; reducing `k` produces false contouring rather than smoother grey transitions. The Nyquist condition applies to sampling: the sampling frequency must exceed twice the highest spatial frequency present.

**Past KTU question:** Illustrate the concept of image sampling and quantization in image processing.

## Image transforms

The 2-D discrete Fourier transform (DFT) is

`F(u,v) = (1/MN) Σx Σy f(x,y) exp[-j2π(ux/M + vy/N)]`.

**Shift property:** translating the image by `(x0, y0)` multiplies the transform by `exp[-j2π(ux0/M + vy0/N)]`. The magnitude spectrum is therefore unchanged and only a linear phase term is added.

**Past KTU question:** "2-Dimensional DFT of a shifted image is unaltered except for a linearly varying phase." Justify with proof.

The **Walsh-Hadamard transform** uses ±1 basis functions instead of complex exponentials. The Hadamard matrix is built recursively:

`H2 = [[1,1],[1,-1]]`, `H2N = [[HN, HN],[HN, -HN]]`.

For `N = 8` the rows of `H8` are the eight Walsh basis functions, each a sequence of eight ±1 values (look at the rows as 1-D patterns: all ones; alternating; pairs; and so on). The transform is `W = (1/N) H8 · f`, and it needs only additions and subtractions.

**Past KTU question:** Construct Walsh basis for N=8.

## Geometric transformations

Using homogeneous coordinates `[x', y', 1]^T = A [x, y, 1]^T`:

- **Translation:** `x' = x + tx`, `y' = y + ty`.
- **Rotation about the origin by θ:** `x' = x cosθ - y sinθ`, `y' = x sinθ + y cosθ`.
- **Scaling:** `x' = sx x`, `y' = sy y`.

An **affine transformation** combines these: `A = [[a, b, tx],[c, d, ty]]`. It preserves straight lines and parallelism but not lengths or angles. Geometric operations require **interpolation** (nearest neighbour, bilinear or bicubic) to fill the output grid.

**Past KTU question:** Define affine transformation and explain how rotation, translation and scaling are done on an image; write about any two geometric transformations.

## Quick self-check

1. How many pixels are in the 8-neighbourhood of an interior pixel?
Answer: Eight - four 4-neighbours plus four diagonals.
2. What is the storage in bits of a 512x512 image with 256 grey levels?
Answer: `512*512*8 = 2,097,152` bits (256 KB).
3. What does the shift property of the DFT say?
Answer: A spatial shift leaves the magnitude unchanged and adds a linear phase term.
