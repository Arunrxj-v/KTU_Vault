# Digital Image Processing (CS463) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module presents the transforms that expose an image in a different basis and the compression methods that exploit the resulting sparsity. It closes with the JPEG, JPEG-2000 and MPEG standards.

## Image transforms
- **Discrete Cosine Transform (DCT):** $F(u,v) = \alpha(u)\alpha(v)\sum_{x,y} f(x,y)\cos\frac{(2x+1)u\pi}{2N}\cos\frac{(2y+1)v\pi}{2N}$. It concentrates energy in few low-frequency coefficients, is real-valued and separable, and is the basis of JPEG.
- **Wavelet transform:** decomposes the image into low-pass and high-pass bands at multiple scales (e.g. Haar, Daubechies). It gives good time-frequency localisation and is the basis of JPEG-2000.
- **Eigen-analysis and SVD:** any matrix can be written $A = U\Sigma V^T$; the singular values in $\Sigma$ order the energy. Keeping the largest singular values gives a low-rank approximation.
- **Principal Component Analysis (PCA):** finds orthogonal directions of maximum variance from the covariance matrix; used for dimensionality reduction and multispectral decorrelation.
- **Radon transform:** integrates the image along lines at angle $\theta$, producing projections; it is the mathematical basis of tomography and can be inverted by filtered back-projection.

**Exam tip:** DCT = real, energy-packing, used in JPEG; wavelet = multi-scale, used in JPEG-2000.

## Image data properties relevant to compression
- **Redundancy:** coding redundancy (unequal symbol probabilities), inter-pixel/spatial redundancy (correlation between neighbours), psychovisual redundancy (details the eye does not notice), and inter-frame redundancy in video.
- Compression ratio = original size / compressed size. **Lossless** methods preserve the image exactly; **lossy** methods accept distortion measured by MSE or PSNR.
- Entropy gives the theoretical lower bound for lossless coding.

## Compression methods
- **Discrete transforms in compression:** transform blocks, quantise the coefficients (the main lossy step), and entropy-code them. Most energy sits in few coefficients.
- **Predictive compression:** encode the difference between a pixel and a prediction from its neighbours (DPCM); differences have a peaked distribution and code cheaply. Used in lossless JPEG and video.
- **Vector quantisation:** divide the image into blocks, replace each block by the index of the closest code-vector from a codebook (trained, e.g. by LBG/k-means). Good compression but expensive search.
- **Hierarchical and progressive compression:** transmit a coarse image first and refine it (pyramids, bit planes), useful for browsing over slow links.
- **Comparison:** lossless methods give low ratios (2-3:1), lossy transform methods much higher (10-30:1) with controlled quality; the choice depends on the application.

## Standards
- **JPEG (still image):** 8x8 blocks, level shift, DCT, quantisation with a quality-scaled table, zig-zag scan, run-length plus Huffman coding. Modes include baseline sequential, progressive and lossless. At high compression, blocking artefacts appear.
- **JPEG-2000:** wavelet transform, embedded bit-plane coding (EBCOT), arithmetic coding; supports lossless and lossy, progressive transmission and regions of interest without blocking artefacts.
- **MPEG (full-motion video):** motion-compensated prediction between frames (I, P and B frames), DCT coding of the motion-compensated residuals, quantisation and entropy coding, plus motion vectors. It exploits temporal redundancy in addition to spatial redundancy.

**Exam tip:** Draw the JPEG encoder block diagram; it is the most common long question from this module.

## Quick self-check
1. **Which transform does JPEG use and why?** The DCT, because it is real, separable and packs energy into few coefficients.
2. **What is the main lossy step in transform coding?** Quantisation of the transform coefficients.
3. **What does MPEG add over JPEG?** Temporal/motion-compensated prediction between video frames.
