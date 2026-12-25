# DIGITAL IMAGE PROCESSING (ECT352) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with two complementary problems: undoing the damage of the imaging process (restoration) and extracting meaningful local structure (features). It develops the degradation model, the unconstrained Lagrange-multiplier and constrained restoration formulations, and inverse filtering with the classic case of uniform linear motion blur. It then introduces feature extraction with Harris corners and SIFT.

## Image Restoration - Degradation Model
The observed image is modeled as

g(x,y) = h(x,y) * f(x,y) + n(x,y)

where h is the degradation (e.g. blur / point spread function), * denotes convolution, and n is noise (Gaussian, salt-and-pepper, uniform or periodic). In matrix form g = H f + n, with H block-Toeplitz. The goal is to estimate f from g. Noise parameters are estimated from flat regions using the histogram and variance.

**Exam tip:** Always state the model first - most restoration marks are for explaining H, n and the estimation strategy.

## Unconstrained Restoration
Minimize the quadratic error ||g − H f̂||². The least-squares solution is

f̂ = (HᵀH)⁻¹ Hᵀ g

Problems: noise amplification (H⁻¹ blows up where H has small eigenvalues) and ill-conditioning. Regularization is added to control it:

min ||g − H f̂||² + λ ||Q f̂||²

The Lagrange multiplier λ (the regularization parameter) balances fidelity to the data against smoothness, and the solution is

f̂ = (HᵀH + λ QᵀQ)⁻¹ Hᵀ g

## Lagrange Multiplier and Constraint Restoration
The constrained formulation minimizes a smoothness measure ||Q f̂||² subject to the constraint ||g − H f̂||² = ||n||² (the residual should equal the known noise energy). The multiplier λ is found by iterating (searching over λ) until the constraint is satisfied. This is the classic constrained least-squares (CLS) restoration: more stable than pure inverse filtering because noise amplification is bounded.

**Exam tip:** Contrast unconstrained (minimize an error alone; unstable) with constrained (minimize a smoothness criterion subject to a noise-energy constraint).

## Inverse Filtering - Removal of Blur Caused by Uniform Linear Motion
For uniform linear motion of length L along the horizontal direction, the PSF in the frequency domain is

H(u,v) = (T/(πuL)) sin(πuL) e^(−jπuL),   with zeros where sin(πuL) = 0

so H has zeros at u = k/L. The direct inverse

F̂(u,v) = G(u,v)/H(u,v)

fails badly at those zeros, where dividing by ≈ 0 amplifies noise without limit. Practical remedies:

- Cut off the frequencies near the zeros.
- Wiener filtering: F̂ = [H*/(|H|² + K)] G, where K ≈ the noise-to-signal power ratio.
- Iterative CLS restoration.

**Exam tip:** Sketch |H(u)| = |sinc| and mark the zeros - that is the origin of the ringing.

## Feature Extraction - Harris Corner Detection
A corner is a point where the intensity changes in all directions - therefore repeatable and distinctive.

- Compute gradients Ix, Iy (e.g. Sobel).
- Structure (second-moment) matrix over a window:

  M = Σ w(x,y) [ [Ix², IxIy], [IxIy, Iy²] ]

- Response R = det(M) − k·trace(M)², typically k = 0.04-0.06, or use the eigenvalues λ1, λ2:
  - both small → flat;
  - one large, one small → edge;
  - both large → corner.
- Steps: gradients → M → response → threshold → non-maximum suppression.
- Properties: rotation invariant, not scale invariant, reasonably fast.

## SIFT (Scale Invariant Feature Transform)
Four stages:

1. **Scale-space extrema detection:** Gaussian-blurred images at multiple scales; the difference of Gaussians D = G(kσ) − G(σ) is searched for local extrema in space and scale → candidate keypoints with a characteristic scale.
2. **Keypoint localization:** fit a 3-D quadratic to reject low-contrast points and edge responses (using the Hessian eigenvalue ratio).
3. **Orientation assignment:** a gradient orientation histogram around the keypoint; the dominant orientation makes the descriptor rotation invariant.
4. **Keypoint descriptor:** a 4×4 grid of 8-bin orientation histograms → a 128-element vector, normalized for illumination invariance.

Properties: scale, rotation and partial illumination invariance; expensive but very distinctive - used for stitching, recognition and tracking.

**Exam tip:** Explain why DoG is an efficient approximation of the scale-normalized Laplacian of Gaussian - and remember the 128-dimensional descriptor.

## Quick self-check
1. *Why does direct inverse filtering fail in the presence of noise?* - Where H is small or zero, 1/H amplifies noise enormously.
2. *What makes the Harris response a corner?* - Both eigenvalues of the structure matrix are large.
3. *How many dimensions does a SIFT descriptor have?* - 128 (4×4 regions × 8 orientation bins).
