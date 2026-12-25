# DIGITAL IMAGE PROCESSING (ECT352) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the higher-level pipeline: describing local appearance with descriptors (HOG, scale-invariant features), classifying images (SVM, decision trees), detecting objects (HOG detector, Viola-Jones), segmenting images (thresholding, region-based, k-means) and cleaning up the result with morphological operations.

## Feature Descriptors - HOG
Histogram of Oriented Gradients:

- Divide the image into cells (e.g. 8×8 pixels) and compute the gradient magnitude and orientation of every pixel.
- Build a 9-bin orientation histogram per cell.
- Group cells into overlapping blocks (e.g. 2×2 cells), contrast-normalize each block (L2) and concatenate → the descriptor vector.
- Why it works: the block normalization gives invariance to local contrast and illumination, while the orientation distribution encodes shape.
- Classic use: pedestrian detection with a linear SVM (Dalal-Triggs).

**Exam tip:** Remember the pipeline: gradient → cell histogram → block normalization → concatenation.

## Scale Invariant Features
- Keypoints detected in scale space (SIFT/SURF/ORB) are repeatable across zoom changes.
- The descriptor is computed relative to the keypoint's scale and orientation, so it is invariant to zoom and rotation.
- Applications: image matching, panorama stitching, object recognition, tracking and 3-D reconstruction (structure from motion).

## Image Classification - Support Vector Machine
- Finds the maximum-margin hyperplane separating two classes: minimize ½||w||² subject to yi(w·xi + b) ≥ 1.
- The kernel trick (linear, polynomial, RBF) maps data implicitly into higher dimensions for non-linear boundaries.
- Extensions: a soft margin with slack variables and cost C for noisy data; multi-class via one-vs-rest or one-vs-one.

## Image Classification - Decision Trees
- Recursive partitioning on feature values: each internal node tests a feature and leaves hold class labels.
- Splits are chosen by information gain or Gini impurity.
- Interpretable and fast, but unstable; ensembles (random forests, boosting) improve accuracy.

## Object Detection Using HOG
- Scan windows over the image in a sliding-window manner at multiple scales.
- Compute HOG features for each window, classify with a trained SVM, and apply non-maximum suppression to merge overlapping detections.
- Limitations: expensive at multiple scales, and sensitive to occlusion and pose.

## Object Detection using Viola-Jones
The first real-time face detector; four key ideas:

1. **Haar-like features** computed from integral images in O(1) per feature - edge and line patterns.
2. **AdaBoost** to select a small number of the most useful features from tens of thousands.
3. **Cascade of classifiers:** most windows are quickly rejected by the cheap early stages, so only face-like windows reach the expensive stages.
4. **Sliding window at multiple scales.**

Advantages: very fast on a CPU, robust to lighting variation; limitations: mostly frontal faces and sensitive to pose.

**Exam tip:** Be ready to explain the cascade idea - it is the reason the algorithm achieved real-time detection.

## Image Segmentation - Thresholding
- Global: choose T from the histogram, e.g. Otsu's method, which maximizes the between-class variance

  σB² = ω0ω1(μ0 − μ1)²

- Adaptive/local: a different threshold per region, for uneven illumination.
- Multi-level thresholding for more than two classes.
- Works best when the histogram is bimodal.

## Region-Based Segmentation
- **Region growing:** start from seeds and merge neighbouring pixels with similar properties (e.g. |f − mean| < T).
- **Region splitting and merging:** split a non-homogeneous region (quadtree), then merge similar adjacent regions.
- **Watershed:** treat the gradient magnitude as a topographic surface and flood from markers - good for touching objects, but prone to over-segmentation without markers.

## Clustering Techniques (k-means)
- Algorithm: initialize k centroids → assign each pixel (or feature vector) to the nearest centroid → recompute the means → repeat until convergence.
- It minimizes the within-cluster sum of squares.
- Issues: choosing k (elbow method, silhouette), sensitivity to initialization (k-means++ helps), and the assumption of spherical clusters.
- For images it can cluster colour, or intensity plus position, for segmentation (e.g. colour quantization).

**Exam tip:** For a colour image's 2-D intensity histogram, k-means segmentation is a common question - show the three steps.

## Morphological Operations
Morphology uses a structuring element (SE) B, with sets being the foreground pixel coordinates.

- **Dilation:** A ⊕ B = {z | (B̂)z ∩ A ≠ ∅} - grows/thickens, filling small gaps and holes.
- **Erosion:** A ⊖ B = {z | Bz ⊆ A} - shrinks/thins, removing small objects and noise.
- **Opening:** A ∘ B = (A ⊖ B) ⊕ B - removes small protrusions and smooths outward edges.
- **Closing:** A • B = (A ⊕ B) ⊖ B - fills small holes and smooths inward edges.
- **Hit-or-Miss transformation:** detects specific patterns using a composite SE with foreground and background parts.
- **Boundary extraction:** β(A) = A − (A ⊖ B).
- **Region filling:** iteratively dilate a seed inside the region, intersecting with the complement of the boundary, until stable.

**Exam tip:** Remember the duality: opening removes noise, closing fills holes - and erosion shrinks while dilation grows according to the SE shape (3×3 square, cross).

## Quick self-check
1. *What provides contrast normalization in HOG?* - Grouping cells into overlapping blocks and normalizing each block's histogram.
2. *Why is a cascade used in Viola-Jones?* - To reject most non-face windows early with cheap classifiers, keeping detection fast.
3. *Define opening.* - Erosion followed by dilation with the same structuring element - it removes small objects while preserving the overall size and shape.
