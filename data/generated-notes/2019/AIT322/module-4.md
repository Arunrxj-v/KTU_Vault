# Concepts In Computer Graphics And Image Processing (AIT322) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers digital image processing: its fundamental steps, system components, digitisation, histograms, enhancement filters, pixel paths, segmentation and edge detection.

## Fundamental steps in DIP
Acquisition → pre-processing → enhancement → restoration → colour processing → compression → morphological processing → segmentation → representation and description → recognition. Advantages: flexible, repeatable, precise analysis with cheap storage and mature algorithms. Disadvantages: huge data volumes, high computation, sensitivity to acquisition quality and artefacts.
**Past KTU question:** Explain the Fundamental steps in Digital Image Processing. What are the advantages and disadvantages of Digital Image Processing?

## Components of an image processing system
Image acquisition (camera/scanner), storage (frame buffer and disk), processing hardware (CPU/GPU), software, display/output, communication networks and the human operator who defines the task.
**Past KTU question:** With the help of a diagram, explain the components of an Image Processing System.

## Sampling and quantisation
Sampling digitises spatial coordinates - how many pixels cover the scene; quantisation digitises intensity - how many grey levels per pixel. More samples give better spatial resolution, more levels better intensity resolution, and both increase file size.
**Past KTU question:** Explain Sampling and Quantization.

## Image storage size
Bits = rows × columns × bits per pixel. A 128×128 image with 256 grey levels (8 bits): 128·128·8 = 131,072 bits = 16 KB. A 1024×1024 raster with 1024 colours (10 bits): 1024·1024·10 = 10,485,760 bits ≈ 1.25 MB.
**Past KTU question:** Find the number of bits required to store a 128 x 128 image with 256 gray levels.
**Past KTU question:** How many bits are required for 1024x1024 raster with each pixel representing 1024 colours?

## Histogram and its significance
A histogram counts pixels per grey level: h(i) = number of pixels with intensity i. It reveals brightness, contrast and modality, and supports threshold selection and equalisation, but it does not preserve spatial structure. Histogram equalisation maps intensities by the cumulative distribution: s = (L−1)·cdf(r)/N, spreading levels for better contrast.
**Past KTU question:** What is the Histogram of an image? Explain the significance of the Histogram.
**Past KTU question:** Apply Histogram equalization of the following image.

## Smoothing vs sharpening
Smoothing suppresses noise with low-pass filters (averaging, Gaussian) at the cost of blurring edges. Sharpening enhances edges with high-pass filters (Laplacian, unsharp masking) at the cost of amplifying noise.
**Past KTU question:** Compare Smoothening and Sharpening in Image Processing.

## Linear vs non-linear filters
Linear filters compute a weighted sum (convolution: mean, Gaussian, Sobel). Non-linear filters order or select neighbours (median, max, min). The median removes salt-and-pepper noise while preserving edges; linear smoothing blurs them.
**Past KTU question:** Compare and contrast linear and non-linear filters used in image processing.

## Pixel adjacency and shortest paths
4-neighbours are horizontal/vertical; 8-neighbours add diagonals. For a value set V, a 4-path uses 4-adjacency between V pixels, an 8-path permits diagonals, and an m-path permits a diagonal only when no other V pixel is 4-adjacent to both endpoints.

Example grid: `1 0 1 / 1 1 0 / 0 1 1`, p = (0,0), q = (2,2), V = {1}. The 4-path is (0,0)-(1,0)-(1,1)-(2,1)-(2,2), length 4; the 8-path can go diagonally via (1,1) to (2,2), length 2; the m-path is length 4 because the diagonal (0,0)-(1,1) is blocked by (1,0), which is 4-adjacent to both. With V = {1,2} more pixels qualify, so paths can only get shorter or stay equal.
**Past KTU question:** Compute the length of shortest 4, 8 and m-path between pixels p and q ... Repeat computations using V={1,2}.

## Segmentation and thresholding
Segmentation partitions the image into meaningful regions. Thresholding methods: global (one threshold from the histogram), adaptive/local (per neighbourhood, good for uneven illumination) and Otsu (maximises between-class variance). Under uniform illumination a global Otsu threshold is usually adequate.
**Past KTU question:** Define Image Segmentation. Discuss on any three thresholding methods used for segmentation.
**Past KTU question:** Suggest an approach of thresholding that should be used in case of uniform illumination.

## Prewitt and Sobel edge detectors
Both estimate the gradient with 3×3 masks. Prewitt: Gx = [−1 0 1; −1 0 1; −1 0 1] (transpose for Gy). Sobel weights the centre row/column by 2: Gx = [−1 0 1; −2 0 2; −1 0 1]. Magnitude = √(Gx² + Gy²), direction = atan2(Gy, Gx). Sobel smooths noise more because of the larger centre weights.
**Past KTU question:** Explain the Prewitt and Sobel edge detectors.

## Applications of DIP
Medical imaging, remote sensing, surveillance and biometrics, industrial inspection, OCR, document restoration, robotics and entertainment.
**Past KTU question:** Give any three applications of digital image processing.

## Quick self-check
1. How do sampling and quantisation differ? - Sampling digitises coordinates; quantisation digitises intensities.
2. What does a histogram not capture? - Spatial arrangement of pixels.
3. Why does the median filter preserve edges better than the mean? - It selects an existing neighbour value instead of averaging across the edge.
