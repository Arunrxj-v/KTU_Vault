# Digital Image Processing (CS463) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Segmentation partitions an image into meaningful regions, and every later measurement depends on it. The three classical families are thresholding, edge-based segmentation and region-based segmentation; matching and evaluation complete the module.

## Thresholding
Thresholding labels a pixel foreground if $f(x,y) > T$: a single global $T$, a variable $T(x,y)$, or multiple bands.
- **Optimal thresholding:** choose $T$ that best separates two grey-level distributions. Otsu's method maximises inter-class variance $\sigma_B^2 = \omega_0\omega_1(\mu_0-\mu_1)^2$ (equivalently minimises intra-class variance). Iterative selection averages the means of the two classes until $T$ is stable.
- **Multi-spectral thresholding:** in colour or multi-band images, threshold a function of the bands (e.g. a vegetation index) or find a decision boundary in feature space.
- Threshold choice is sensitive to illumination, so shading correction often precedes it.

**Exam tip:** Write the Otsu criterion as between-class variance maximisation; it is a frequent 3-mark question.

## Edge-based segmentation
1. **Edge image thresholding:** a gradient image is thresholded, giving edge candidates; hysteresis helps keep weak edges connected to strong ones.
2. **Edge relaxation:** candidate edges are iteratively strengthened or weakened using their neighbours' compatibility, producing cleaner curves.
3. **Border tracing:** follow an edge from a start point using local connectivity; used to turn edge maps into closed contours.
4. **Border detection as graph searching:** pixels form graph nodes, and the best path between two points is found by cost minimisation. **Dynamic programming** solves the same problem efficiently for a fixed start and end by minimising cumulative edge cost.
5. **Hough transform:** each feature point votes for all parameter sets consistent with it; peaks in parameter space correspond to lines ($\rho = x\cos\theta + y\sin\theta$) or circles. It detects global shapes despite gaps and noise, at the cost of memory and peak ambiguity.
6. **Border detection using border location information:** expected position or shape guides the search.
7. **Region construction from borders:** connect borders and fill enclosed regions; broken borders require gap filling.

## Region-based segmentation
- **Region merging:** start from small regions or individual pixels and merge neighbours whose properties are similar, using a homogeneity criterion.
- **Region splitting:** start with the whole image and split a region if it is not homogeneous, typically into quadrants (quadtree).
- **Splitting and merging:** alternate both operations; merge only adjacent regions that satisfy the similarity test.
- **Watershed segmentation:** treat the grey level as a topographic surface, flood it from minima, and place boundaries where basins meet. Over-segmentation is controlled by markers or by merging.

**Exam tip:** Watershed on a gradient image with markers is the standard fix for over-segmentation.

## Matching
- **Template matching:** cross-correlate a template with the image, or minimise a distance such as sum of squared differences; normalised correlation is robust to brightness changes.
- **Control strategies in templating:** search the whole image, use a coarse-to-fine pyramid, or restrict to regions proposed by other segmentation steps.
- **Evaluation issues:** segmentation has no single ground truth. Quality is judged by supervised measures (comparing with expert masks, e.g. Dice or Jaccard indices), unsupervised measures (region uniformity, contrast across boundaries), or application performance. Over- and under-segmentation must both be reported.

## Quick self-check
1. **What does Otsu's method maximise?** The between-class variance of the grey-level histogram.
2. **How does the Hough transform detect lines?** Each edge point votes in $(\rho,\theta)$ space, and a peak is a line.
3. **How is watershed over-segmentation reduced?** Use marker-controlled watershed or merge the resulting regions.
