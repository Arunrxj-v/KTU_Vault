# DIGITAL IMAGE PROCESSING (ECT352) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from representation to transformation and enhancement. It first treats the 2-D transforms used everywhere in image processing - DFT, DCT, KL transform and SVD. It then covers spatial-domain enhancement: point processing, histogram techniques, image subtraction and averaging, and smoothing/sharpening filters. It ends with frequency-domain low-pass and high-pass filtering.

## 2D DFT and Its Properties
For an M×N image f(x,y):

F(u,v) = (1/MN) ΣΣ f(x,y) e^(−j2π(ux/M + vy/N))

Properties:

- **Linearity, periodicity, conjugate symmetry** (for a real image F(−u,−v) = F*(u,v)).
- **Separability:** the 2-D DFT can be computed as two 1-D DFTs (rows, then columns) - the basis of the FFT.
- **Translation:** shifting the image only changes the phase; the magnitude is unchanged.
- **Convolution theorem:** convolution in space equals multiplication in frequency - the core of frequency-domain filtering.
- The spectrum is usually displayed with the origin shifted to the centre (fftshift).

**Exam tip:** Remember that filtering in the frequency domain is exactly convolution with the filter's spatial kernel (with circular boundary effects).

## DCT
- The DCT expresses the image as a sum of cosine basis functions.
- It is real-valued and has excellent energy compaction: most of the energy of a natural image lands in a few low-frequency coefficients.
- It is the basis of JPEG compression, where each 8×8 block is DCT'd and then quantized.

## KL Transform
- The Karhunen-Loeve (Hotelling) transform uses the eigenvectors of the image covariance matrix.
- It is optimal in the mean-square-error sense: it decorrelates the data and packs the most energy into the fewest coefficients.
- Drawbacks: the basis depends on the data and there is no fast algorithm, so it serves as a benchmark rather than a real-time tool.

## Singular Value Decomposition
- A = U Σ Vᵀ, with U and V orthogonal and Σ diagonal of singular values σ1 ≥ σ2 ≥ ... ≥ 0.
- Keeping only the top k terms gives a low-rank approximation that is optimal in the Frobenius norm - the basis of SVD compression.
- Used for compression, noise reduction and face recognition (eigenfaces).

**Exam tip:** A common numeric question gives the singular values and asks for the compression ratio or the energy retained.

## Image Enhancement - Spatial Domain Point Processing
Operations on a single pixel:

- **Negative:** s = 255 − r.
- **Log:** s = c log(1 + r) - expands dark values and compresses bright ranges (good for Fourier spectra).
- **Power-law (gamma):** s = c r^γ - γ < 1 brightens, γ > 1 darkens.
- **Contrast stretching:** piecewise linear mapping.
- **Thresholding:** s = 1 if r > T, else 0.

## Histogram Processing
- The histogram h(rk) counts pixels at each intensity, and is normalized to a probability.
- **Histogram equalization:** s = T(r) = (L−1)·Σ p(rj), using the cumulative distribution. It flattens the histogram and maximizes contrast (an approximately uniform output). It is a point operation with a global effect.
- **Histogram matching (specification):** transform to a desired distribution with a two-step CDF mapping.
- **Local adaptive equalization** handles non-uniform illumination.

**Exam tip:** Equalization is guaranteed to be monotonic (order-preserving), and its output is approximately uniform - a classic 9-mark explanation or numeric question.

## Image Subtraction and Image Averaging
- **Subtraction:** g(x, y) = f1(x, y) − f2(x, y) - used for change detection, background removal and angiography; an offset is needed to avoid negative clipping.
- **Averaging:** for M noisy copies of the same scene, the average reduces the random noise variance by a factor M (SNR improves by √M). Used in astronomical imaging and denoising of repeated captures.

## Spatial Filtering - Smoothing Filters
Convolution with a kernel (mask):

- **Mean / box filter:** a simple average; blurs edges.
- **Gaussian filter:** a weighted average, isotropic and better at preserving edges; separable, hence fast.
- **Median filter:** non-linear; excellent for salt-and-pepper noise while preserving edges.

Applications: noise reduction before segmentation or detection. The cost is blurring, which reduces detail - a trade-off.

## Spatial Filtering - Sharpening Filters
- **Laplacian:** second-derivative kernel (e.g. [[0,1,0],[1,−4,1],[0,1,0]]) detects edges; add it to the original to sharpen: g = f + c·∇²f.
- **Unsharp masking:** subtract a scaled blurred copy: g = f + k(f − blur). High boost when k > 1.
- **Sobel/Prewitt gradients:** first derivatives giving edge magnitude and direction.

**Exam tip:** The sum of a smoothing kernel equals 1 (it preserves brightness), while the sum of a derivative kernel equals 0.

## Frequency Domain Methods - Low-Pass and High-Pass Filtering
- Multiply the centred DFT by H(u,v) and take the inverse transform.
- **Low-pass** (ideal, Butterworth, Gaussian): removes high frequencies - smoothing and denoising, at the cost of ringing (ideal) or blur.
- **High-pass** (H_HP = 1 − H_LP): enhances edges and fine detail, at the cost of amplifying noise.
- **Notch filters** remove periodic noise.
- The ideal filter rings (Gibbs phenomenon) because of its sharp cutoff; Butterworth trades cutoff sharpness against ringing; the Gaussian is ringing-free but gentler.

**Exam tip:** Explain ringing as the inverse transform of a truncated sinc-like response - and note that Gaussian filters avoid it.

## Quick self-check
1. *Which transform has optimal energy compaction?* - The KL transform, since it decorrelates the data - though the DCT approximates it with a fast algorithm.
2. *What is the effect of averaging M noisy images?* - The noise variance drops by a factor M (SNR improves by √M).
3. *Why does an ideal low-pass filter cause ringing?* - Its abrupt cutoff corresponds to a sinc-like spatial kernel with oscillating tails (Gibbs phenomenon).
