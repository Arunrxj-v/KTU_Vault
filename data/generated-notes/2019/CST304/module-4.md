# Computer Graphics And Image Processing (CST304) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces digital image processing: what an image is as two-dimensional data, how it is represented in grayscale, binary and colour form, the standard processing pipeline and its components, sampling and quantization, resolution, pixel neighbourhood relations, and the convolution operation that underlies spatial-domain filtering.

## Introduction and Applications
Image processing manipulates digital images to improve their appearance or extract information. Applications include medical imaging (X-ray, CT, MRI), satellite and remote sensing, industrial inspection, robotics and machine vision, document processing and OCR, surveillance, and multimedia compression.

## Image as 2D Data
A digital image is a function $f(x, y)$ where $x, y$ are spatial coordinates and the value is intensity. It is sampled into a finite array of pixels - a matrix of rows and columns.

- **Binary image:** each pixel is 0 or 1 (one bit).
- **Grayscale image:** each pixel is a shade, typically 0-255 (8 bits).
- **Colour image:** three channels, e.g. RGB, each an 8-bit plane (24 bits per pixel).

## Fundamental Steps in Image Processing
1. Acquisition (camera/scanner)
2. Preprocessing (noise reduction, enhancement)
3. Segmentation (separating objects from background)
4. Representation and description (features)
5. Recognition and interpretation

## Components of an Image Processing System
- **Image sensors** (capture)
- **Specialized processing hardware**
- **Computer** (general purpose)
- **Software** (algorithms)
- **Mass storage** (images are large)
- **Displays** (monitors)
- **Hardcopy devices** (printers)
- **Networking** (transmission)

## Coordinate Conventions
Common conventions put the origin at the top-left, with x increasing to the right (column index) and y increasing downward (row index), so $f(x,y)$ is often written with row first: $f(row, column)$.

## Sampling and Quantization
- **Sampling** digitizes the spatial coordinates - how many pixels per unit area.
- **Quantization** digitizes the amplitude - how many intensity levels per pixel.

**Spatial resolution** is the pixel density; **gray-level resolution** is the number of distinct intensity levels (bit depth). Reducing either produces visible artifacts: jaggies/blockiness from low spatial resolution, false contouring (posterization) from low gray-level resolution.

**Exam tip:** be able to compute storage: $M \times N \times k$ bits for an $M\times N$ image with $k$ bits per pixel.

## Basic Relationships Between Pixels
- **Neighbourhood:** the 4-neighbours $N_4$ (up, down, left, right); the 8-neighbours $N_8$ adds diagonals.
- **Adjacency:** two pixels are adjacent if they are neighbours and their values lie in the same set (e.g. both in $V$).
- **Connectivity:** a path of adjacent pixels with values in $V$ means they are connected. 4-connectivity and 8-connectivity give different object counts for the same image.
- **Distance measures:** Euclidean, city-block ($D_4$), and chessboard ($D_8$).

## Spatial Domain Convolution
A spatial mask (kernel) $w$ of size $m\times n$ is slid over the image:

$$g(x,y) = \sum_{s=-a}^{a}\sum_{t=-b}^{b} w(s,t)\, f(x+s, y+t)$$

Convolution flips the kernel; correlation does not. Kernels are normalized so that total weight equals 1 to preserve brightness. Border handling uses zero padding, replication or mirroring.

## Quick self-check
1. **What is the difference between sampling and quantization?** Sampling digitizes position; quantization digitizes intensity.
2. **What artifact does low gray-level resolution cause?** False contouring / posterization.
3. **Why normalize a smoothing kernel?** So the average brightness is preserved (weights sum to one).
