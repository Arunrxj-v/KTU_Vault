# Soft Computing Techniques (MR402) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module applies soft computing to practical problems: colour recipe prediction and paint manufacturing, nearest-neighbour pattern recognition, adaptive systems and robotics. It also introduces the kinematic vocabulary (joint variables, kinematic chain, forward and inverse kinematics, Denavit-Hartenberg convention) needed for robot modelling.

## Colour recipe prediction and paint manufacturing intelligence

A colour recipe system predicts the pigment mixture that reproduces a target colour. The typical architecture:

- **Input:** target colour coordinates or spectral reflectance.
- **Colour database:** pigment characterisations, existing recipes.
- **Prediction engine:** neural network, GA or ANFIS mapping colour to concentrations.
- **Recipe correction:** iterative adjustment using measured trial batches.
- **Output:** recipe with concentrations, cost and predicted $\Delta E$.

The intelligence comes from learning pigment interactions instead of relying only on linear Kubelka-Munk approximations. ANFIS is especially suitable because it combines learning with interpretable rules, and can be trained to predict colour efficiency parameters.

**Past KTU question:** Outline the architecture of colour paint manufacturing intelligence, and describe the input-output relation in a colour recipe prediction system with a diagram.

## Nearest-neighbour algorithms

The nearest-neighbour (k-NN) algorithm stores all training examples and predicts by looking at the closest ones.

1. Choose $k$ and a distance measure (Euclidean, Manhattan, cosine).
2. Compute the distance from the query to every training point.
3. Select the $k$ nearest.
4. For classification, take the majority vote; for regression, take the mean.

- It is a lazy learner: no explicit training phase, all work happens at prediction time.
- Feature scaling is essential because distance is scale-sensitive.
- Choice of $k$ trades off noise sensitivity (small $k$) against over-smoothing (large $k$).

**Past KTU question:** Explain the nearest-neighbouring algorithm.

## Robotics: kinematic chain and joint variables

- **Joint variables:** the parameters that describe relative motion at each joint - the angle $\theta$ for revolute joints and the displacement $d$ for prismatic joints.
- **Kinematic chain:** the ordered sequence of links and joints connecting the base to the end effector.
- **Forward kinematics:** given joint variables, compute the end-effector position and orientation. It is a direct, unique product of transformation matrices.
- **Inverse kinematics:** given the desired end-effector pose, find joint variables. It is harder: equations are non-linear, solutions may be multiple or none, and singularities can occur.

| Aspect | Forward kinematics | Inverse kinematics |
|---|---|---|
| Input | Joint variables | End-effector pose |
| Output | End-effector pose | Joint variables |
| Nature | Direct, unique | Non-linear, often multiple solutions |
| Use | Simulation, verification | Trajectory planning, control |

**Past KTU question:** Compare the forward and inverse kinematics problems, describe the joint variables used in soft computing, and write a note on the Denavit-Hartenberg convention in the forward kinematic problem.

## The Denavit-Hartenberg convention

The D-H convention attaches a frame to every link with four parameters: link length $a_i$, link twist $\alpha_i$, link offset $d_i$ and joint angle $\theta_i$. The transform is

$$A_i = R_z(\theta_i)\, T_z(d_i)\, T_x(a_i)\, R_x(\alpha_i)$$

so the end-effector pose is $T_0^n = A_1 A_2 \cdots A_n$. It uses the minimum four parameters per joint and gives a standard, compact robot model.

## Adaptive systems

Adaptive systems modify their own behaviour to changes in environment or performance. Soft computing supplies the adaptation mechanisms: neural networks tune parameters, fuzzy logic encodes expert rules, and evolutionary algorithms optimise structure. Applications include adaptive control, noise cancellation, channel equalisation and fault diagnosis.

**Past KTU question:** Write applications of adaptive systems.

## Quick self-check

1. **Which is harder, forward or inverse kinematics?** Inverse kinematics, because it is non-linear and may have multiple solutions.
2. **How many parameters does a D-H transform use per joint?** Four: $a_i$, $\alpha_i$, $d_i$, $\theta_i$.
3. **Why is k-NN called lazy learning?** It generalises only at query time and does no model building during training.
