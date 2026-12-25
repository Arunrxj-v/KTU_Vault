# Robotics and Automation (MRT302) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module addresses robot navigation: representing position, localization and mapping (including SLAM), path planning with graph search and potential fields, obstacle avoidance algorithms, and navigation architectures.

## Representing robot position
A robot's pose is its position and orientation in a chosen frame.
- In 2D: `(x, y, θ)`; in 3D: position plus orientation (Euler angles, quaternions or rotation matrices).
- Global coordinates are fixed to the environment; local coordinates move with the robot.
- Odometry gives relative motion; landmarks or maps give absolute corrections.
- Uncertainty is represented probabilistically, often as a Gaussian with mean and covariance.
**Exam tip:** Distinguish pose (position + orientation) from position alone.

## Reactive navigation and localization
Reactive navigation chooses actions directly from sensor readings, without a full map.
- Behaviour-based control combines simple reactions (wall following, obstacle avoidance).
- Localization is the problem of determining the robot's pose in a known map.
- Challenges: sensor noise, ambiguous environments, dynamic obstacles, and odometry drift.
- Solutions fuse multiple sensors and use probabilistic state estimation.
**Exam tip:** Reactive is fast but can get trapped in local minima; deliberative planning uses a map.

## Map representation
Maps may be continuous or decomposed.
- Continuous representations: geometric maps (lines, polygons), occupancy grids, feature maps.
- Decomposition strategies: exact cellular decomposition, fixed grid, quadtree and topological graphs.
- Current challenges: scalability, dynamic environments, efficient updates, and semantic richness.
- Choice depends on sensors, environment and task.
**Exam tip:** Compare metric (grid/geometric) with topological maps: accuracy versus compactness.

## Probabilistic map-based localization (Kalman)
Localization estimates the posterior of the pose given sensor history.
- Kalman filter for linear/Gaussian systems: predict with the motion model, correct with the measurement model.
- Extended Kalman filter linearizes nonlinear motion and sensor models about the current estimate.
- Markov localization represents the full distribution over poses; particle filters handle multimodal beliefs.
- The Kalman method is efficient but assumes unimodal uncertainty.
**Exam tip:** Remember the two steps: prediction (motion) and update (measurement).

## Autonomous map building and SLAM
Mapping estimates the environment while localization estimates the pose; doing both together is SLAM.
- Mathematical definition: estimate the joint posterior `p(x_{1:t}, m | z_{1:t}, u_{1:t})` of robot path and map given measurements and controls.
- Types: EKF-SLAM, particle-filter SLAM (FastSLAM), graph-based SLAM, visual SLAM.
- Loop closure detects revisited places and corrects accumulated drift.
- Data association (matching observations to landmarks) is a central difficulty.
**Exam tip:** SLAM is a chicken-and-egg problem: you need the map to localize and the pose to map.

## Path planning: graph search algorithms
Planning finds a collision-free path from start to goal.
- Convert the free space into a graph (visibility graph, grid, roadmap).
- Breadth-first search explores by layers; complete and optimal for unweighted graphs but memory heavy.
- Depth-first search dives deep; low memory, but not optimal and can be slow.
- Dijkstra's algorithm finds shortest paths with nonnegative costs using a priority queue.
- A* adds a heuristic `h(n)` to focus the search: `f = g + h`; admissible heuristics guarantee optimality.
- D* replans efficiently when the environment changes.
**Exam tip:** A* with `h = 0` is Dijkstra; A* with a good admissible heuristic is both complete and optimal.

## Potential field planning
The environment is modelled as artificial forces on the robot.
- Attractive potential pulls the robot toward the goal; repulsive potential pushes it from obstacles.
- The robot follows the negative gradient, `F = -∇U`.
- Advantages: simple and smooth, good for local reactive control.
- Limitation: local minima (e.g., a U-shaped obstacle) can trap the robot.
**Exam tip:** Mention the local-minimum problem and a remedy (random walk, navigation function, hybrid planner).

## Obstacle avoidance
Local methods keep the robot safe while following a path.
- Bug algorithms: follow the boundary of an obstacle until the goal is reachable again (Bug0, Bug1, Bug2).
- Vector Field Histogram (VFH): builds a polar histogram of obstacle density and selects the best free direction.
- Dynamic window approach (DWA): searches the space of admissible velocities given acceleration limits, optimizing heading, clearance and speed.
**Exam tip:** Bug algorithms guarantee reaching the goal, while potential-field methods do not.

## Navigation architectures
Architectures organize perception, planning and control.
- Deliberative: plan with a world model, then execute; robust but slow to react.
- Reactive: sense–act behaviours; fast but no global guarantee.
- Hybrid: layered combination (planner, sequencer, controller) for both.
- Modularity for code reuse and sharing means separating perception, localization, planning and control into reusable components.
**Exam tip:** Describe a hybrid architecture as a three-layer stack: planner, sequencer, controller.

## Quick self-check
1. What does SLAM estimate? Answer: The joint posterior of robot path and map.
2. Which search is optimal with an admissible heuristic? Answer: A*.
3. What is the main failure of potential fields? Answer: Local minima.
