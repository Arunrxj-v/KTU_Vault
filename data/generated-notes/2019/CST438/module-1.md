# Image Processing Technique (CST438) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Image processing treats an image as a mathematical object: a sampled function of intensity. This module covers representation, a classic visual illusion, the transform family that moves an image into a more convenient basis, and interpolation.

## Image representation
A digital image is a 2-D array of pixels, each holding an intensity (or colour vector) quantised to a finite set of levels.

- A **binary image** has one bit per pixel: values are only 0 or 1.
- A **grayscale image** usually has 8 bits per pixel, giving 256 intensity levels.
- Colour images add channels (RGB, HSV, YCbCr).

**Past KTU question:** Differentiate between a binary image and a grayscale image.

**Exam tip:** Compare bit depth, number of levels, and typical use.

## Mach bands effect
The Mach bands effect is the optical illusion in which a band of uniform intensity beside a boundary appears brighter on the light side and darker on the dark side than it physically is.

- It arises from lateral inhibition in the human visual system: neighbouring receptors inhibit each other.
- Perceived intensity is enhanced near edges even when the physical intensity changes smoothly.
- It shows that perception is not a simple pointwise copy of the image.

**Past KTU question:** What is Mach bands effect?

## Unitary transforms
A transform matrix A is unitary when A A*ᵀ = I, so its inverse is its conjugate transpose.

Properties:
- Energy preservation (Parseval's theorem).
- Separability: a 2-D transform can be computed as two 1-D transforms.
- Orthogonal basis vectors.
- The DFT, DCT, and Hadamard transform are unitary, which makes them stable and invertible.

**Past KTU question:** Write any two properties of unitary transforms.

## Hadamard transform
The Hadamard transform uses basis matrices with entries +1 and -1.

Recursive definition:
H₁ = [1], and H₂ₙ = [[Hₙ, Hₙ], [Hₙ, -Hₙ]].

Hence H₂ = [[1,1],[1,-1]] and

H₄ =
[1 1 1 1;
 1 -1 1 -1;
 1 1 -1 -1;
 1 -1 -1 1]

Dividing by 2 gives the unitary normalisation.

**Past KTU question:** Write the recursive definition of a Hadamard Transform and construct a 4x4 Hadamard matrix.

## Discrete Cosine Transform (DCT)
The 1-D DCT of a length-N signal f(x) is
F(u) = α(u) Σₓ f(x) cos[(2x+1)uπ/(2N)],
with α(0) = √(1/N) and α(u) = √(2/N) for u > 0.

For N = 2:
C = (1/√2) [[1, 1], [1, -1]].
Since C·Cᵀ = I, C is unitary.

The 2-D DCT applies the 1-D transform to rows, then to columns. In compression most energy concentrates in few low-frequency coefficients, which can then be quantised coarsely.

**Past KTU questions:** Define DCT of an image and verify whether the DCT matrix is unitary for N=2. Compute the 2D DCT of a 4x4 image matrix and explain the significance of DCT in image compression.

**Exam tip:** For the 4x4 computation, show the row transform and column transform separately - marks are for method as well as numbers.

## Interpolation
Interpolation estimates pixel values at positions that were not sampled; it is used in zooming, rotation, and resizing.

- **Nearest neighbour:** copy the closest pixel; fast but blocky.
- **Bilinear:** weighted average of the four surrounding pixels; smoother, slightly blurry.
- **Bicubic:** 16 neighbours with cubic weights; sharper, more computation.

**Past KTU question:** Explain any three interpolation techniques.

## Quick self-check
1. How many intensity levels does an 8-bit grayscale image have? - 256.
2. Why is the DCT useful in compression? - It concentrates energy into few low-frequency coefficients.
3. What causes Mach bands? - Lateral inhibition in the human visual system near intensity edges.
