# Digital Image Processing And Machine Vision (MR304) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces unitary image transforms used for compression and analysis - the Walsh transform and the Haar wavelet - then compares JPEG and MPEG compression. Transforms convert spatial data into coefficients that concentrate energy into fewer values.

## Walsh transform
The Walsh (Walsh-Hadamard) transform uses an orthogonal kernel whose entries are only +1 and -1. For N = 2^n:

W(u) = (1/N) Σ_{x=0..N-1} f(x) Π_i (-1)^{b_i(x) b_i(u)}

where b_i is the i-th bit of the index. The transform matrix is built recursively:

H_2 = [[1, 1], [1, -1]],  H_{2N} = [[H_N, H_N], [H_N, -H_N]]

**Importance:** it requires only additions and subtractions (no multiplications), has a fast algorithm (FWHT, O(N log N)), compacts energy well for many images, and is easy to implement in hardware - so it is used in pattern recognition, image coding and feature extraction. Its disadvantage is that the basis functions are square waves, so it is less effective than the DCT at decorrelating smooth natural images.

**Past KTU question:** What is Walsh transform? Mention its importance.

## Haar wavelets
The Haar wavelet is the simplest orthonormal wavelet. Its scaling function is 1 on [0, 1), and its wavelet is +1 on [0, 1/2) and -1 on [1/2, 1). A one-level transform pairs neighbouring samples: the average (approximation) captures the local mean and the difference (detail) captures the local variation. Repeating on the approximation gives a multi-level decomposition. Because most detail coefficients of smooth images are small, keeping only the large ones compresses the image with controlled loss - the basis of lossy wavelet compression.

**Past KTU question:** Define 'Haar' Wavelets as a lossy image compression technique.

## Wavelet coding block diagram
Encoder: input image → forward DWT (multi-level) → quantization of coefficients (with a bit-allocation scheme) → entropy coding (e.g. Huffman/arithmetic) → bitstream.
Decoder: bitstream → entropy decoding → dequantization → inverse DWT → reconstructed image.
The wavelet transform decorrelates the image; quantization discards small detail coefficients; entropy coding exploits remaining statistical redundancy.

**Past KTU question:** Explain the block diagram of wavelet coding.

## JPEG vs MPEG
**JPEG** compresses still images: colour conversion, 8x8 block DCT, quantization with a quality-scaled table, zig-zag ordering, and Huffman/arithmetic entropy coding. It is intra-frame only.
**MPEG** compresses video: it adds motion compensation and temporal prediction, producing I-frames (intra-coded), P-frames (predicted from earlier frames) and B-frames (bidirectional prediction), with the residual coded by DCT like JPEG.
So JPEG exploits spatial redundancy in one image, while MPEG additionally exploits temporal redundancy between frames. JPEG is suited to photographs; MPEG to moving video.

**Past KTU question:** Differentiate JPEG compression from MPEG compression.

## Quick self-check
1. **Why is the Walsh transform cheap in hardware?** Its kernel entries are ±1, so only additions/subtractions are needed.
2. **What does the Haar detail coefficient measure?** The difference between neighbouring halves (local variation).
3. **What does MPEG exploit that JPEG does not?** Temporal redundancy between frames via motion compensation.
