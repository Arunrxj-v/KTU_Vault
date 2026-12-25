# Foundations Of Deep Learning (AIT401) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers training deep networks: gradient descent variants, regularisation, dropout, batch normalisation, early stopping and the vanishing/exploding gradient problem.

## Gradient descent and variants
Update rule: θ ← θ − η·∇θL(θ). Batch gradient descent uses the whole dataset (stable but slow), stochastic gradient descent uses one sample (noisy but fast) and mini-batch uses a small batch (the practical standard).
**Past KTU question:** Explain Gradient descent.
**Past KTU question:** Describe Gradient Descent algorithm and the variants in detail.

## Momentum vs NAG
Momentum accumulates velocity: v ← βv + η∇L(θ); θ ← θ − v, which damps oscillation and accelerates along consistent directions. Nesterov accelerated gradient evaluates the gradient after a look-ahead step: v ← βv + η∇L(θ − βv); θ ← θ − v, so it corrects course before overshooting. Momentum reacts late; NAG anticipates.
**Past KTU question:** Differentiate Gradient descent with Momentum and NAG.

## Sigmoid/tanh and the vanishing gradient
The sigmoid derivative is at most 0.25 and tanh's at most 1; multiplied across many layers by the chain rule, the gradient shrinks exponentially toward the input, so early layers learn very slowly. Saturating regions with derivatives near zero make it worse.
**Past KTU question:** How does sigmoid and tanh activation function contribute to vanishing gradient problem?

## Vanishing and exploding gradients
The gradient at an early layer is a product of layer Jacobians: ∂L/∂h1 = (∂L/∂hL)·Π ∂h_i/∂h_{i−1}. If the factors' magnitudes are below 1 the product vanishes; above 1 it explodes. Diagram: input → [W1, σ] → [W2, σ] → ... → [WL, σ] → loss, with the gradient flowing backward as a long chain of products. Remedies: ReLU, good initialisation, batch normalisation, residual connections, and gradient clipping for explosion.
**Past KTU question:** How does the vanishing gradient problem impact the learning process in a neural network? Illustrate this issue using a basic network diagram.
**Past KTU question:** Write a note on vanishing and exploding gradient problem.

## Overfitting and adding a penalty
Overfitting means fitting noise: low training error but high validation error. Penalising large weights adds λR(w) to the training objective, usually L2 (λ‖w‖²) or L1 (λ|w|); the penalty is added to the cost function being minimised during training, not to the reported validation loss. It is also called weight decay.
**Past KTU question:** What is overfitting and how can it be addressed by adding a penalty? Where is the penalty added?

## Regularisation schemes
L1/L2 weight decay, dropout, early stopping, data augmentation, batch normalisation, noise injection and max-norm constraints are the common schemes.
**Past KTU question:** Explain various regularization schemes.

## Dropout as an ensemble
Each training step randomly drops units with probability p, producing a different thinned subnetwork; all subnetworks share weights, so training implicitly fits an exponential ensemble. At test time the full network is used with scaled weights (or inverted dropout during training), approximating the ensemble average and reducing variance.
**Past KTU question:** How does dropout act as an ensemble model?

## Batch normalisation
For each mini-batch and channel, compute μ and σ², normalise x̂ = (x − μ)/√(σ² + ε), then apply learned scale and shift y = γx̂ + β. It stabilises activations, allows higher learning rates, speeds convergence and has a mild regularising effect; it is usually placed before the activation.
**Past KTU question:** Describe the need of batch normalization layer in a deep learning architecture.

## Early stopping
Monitor validation loss each epoch; stop when it has not improved for `patience` epochs and restore the best checkpoint. It prevents overfitting without changing the model, acting as an implicit regulariser.
**Past KTU question:** What is early stopping?

## Saddle points vs minima and maxima
Plotting loss against a parameter: a local maximum falls in every direction, a local minimum rises in every direction, a global minimum is the lowest of all, and a saddle point falls in one direction while rising in another (zero gradient but not an extremum). In high-dimensional networks, saddle points are far more common than local minima.
**Past KTU question:** Point out the difference between saddle points, local minimum and maximum, global minimum and maximum with help of a graph.

## Data augmentation: not blindly
No - augmentation must preserve label semantics and match the test distribution. Rotating digits can turn 6 into 9, aggressive cropping can remove the object, and colour jitter can destroy medically meaningful features. Augmentations should be validated on a held-out set rather than applied blindly.
**Past KTU question:** Can we apply data augmentation blindly? Justify.

## Quick self-check
1. What does momentum add to SGD? - A velocity term that smooths updates.
2. Where is a weight penalty added? - To the training loss/cost function.
3. Why does batch normalisation help training? - It keeps activations well scaled, stabilising and speeding optimisation.
