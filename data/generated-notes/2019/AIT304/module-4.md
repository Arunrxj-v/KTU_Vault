# Robotics And Intelligent System (AIT304) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers robot control, vision, localization, mapping, SLAM and path planning - from PID loops and the seven-stage vision pipeline to Dijkstra, D*, potential fields and bug algorithms.

## PID control
u(t) = Kp·e(t) + Ki·∫e dt + Kd·de/dt, where e is the error between setpoint and measurement. The proportional term reacts to the present error, the integral removes steady-state offset, and the derivative damps overshoot. Tuning balances speed against stability: excess Kp oscillates, Ki winds up and Kd amplifies noise.
**Past KTU question:** Describe the working of a PID control system.

## Seven stages of robotic vision
Acquisition → pre-processing (noise removal, enhancement) → segmentation → feature extraction → detection/description → recognition and classification → interpretation and decision. Each stage reduces raw pixels to actionable understanding.
**Past KTU question:** Explain the seven stages of robotic vision.

## Localization problems
Position tracking (initial pose known), global localization (initial pose unknown, multi-modal belief) and the kidnapped-robot problem (sudden pose change). Challenges include odometry drift, sensor noise, environment symmetry, dynamic objects and map errors.
**Past KTU question:** Identify mobile robot localization problems.

## Localization block diagram
Motion command u → motion model → predicted pose belief; sensor reading z → measurement model compared with the map → correction (Kalman or particle filter) → updated pose estimate, fed back to prediction.
**Past KTU question:** Describe the concept of mobile robot localization with suitable Block diagram.

## Odometric error model
Errors come from wheel slip, unequal wheel diameters, encoder resolution and axle misalignment. Systematic errors grow with distance; non-systematic errors are random. The model propagates pose covariance: x_k = f(x_{k−1}, u_k) + w_k, with covariance from the Jacobians and motion noise. Since error accumulates without bound, odometry must be corrected by external sensors.
**Past KTU question:** Derive the error model for odometric position estimation in mobile robots.

## Map representation: challenges and decomposition
Challenges: memory at fine resolution, accuracy vs scalability, uncertainty, dynamic environments and data association. Decomposition strategies split the map into cells, regions or features: uniform occupancy grids, hierarchical quad-trees, topological graphs and geometric feature maps.
**Past KTU question:** Mention any three challenges faced in map representation.
**Past KTU question:** Explain the Decomposition strategies used in map representation.

## SLAM
SLAM estimates p(x_t, m | z_1:t, u_1:t) - the joint posterior over robot path x and map m given observations z and controls u. Localization assumes a known map; mapping assumes known poses; SLAM couples both. Real challenges are computational cost, data association, loop closure and dynamic environments.
**Past KTU question:** State the mathematical definition of SLAM and explain the concept with respect to localization and mapping in mobile robots.
**Past KTU question:** List and explain the major challenges faced in implementing SLAM in real-world environments.

## Path planning: BFS vs DFS
BFS expands level by level with a queue: complete and shortest in unweighted graphs, but O(b^d) memory. DFS expands deep with a stack: little memory, not optimal, and can wander down deep branches. Dijkstra generalises BFS to weighted graphs.
**Past KTU question:** What is the difference between breadth-first search and depth-first search in path planning?
**Past KTU question:** Compare any two traversal algorithms.

## Dijkstra's algorithm
Set dist[start] = 0 and the rest to ∞; repeatedly extract the unvisited node with the smallest distance and relax its neighbours: dist[v] = min(dist[v], dist[u] + w(u,v)). Example: edges A-B 2, A-C 5, B-C 1 → extract A (B = 2, C = 5); extract B (C = min(5, 3) = 3); extract C. The shortest path A→B→C costs 3.
**Past KTU question:** Explain Dijkstra's algorithm for path planning in mobile robots with a suitable example.

## D* algorithm
D* searches backward from the goal and builds a cost field. When obstacles appear it repairs only the affected part of the field instead of replanning from scratch, which suits dynamic environments.
**Past KTU question:** Explain the D* algorithm with a suitable example.

## Potential field planning
The goal attracts and obstacles repel; the robot follows the negative gradient. It is fast and smooth but suffers from local minima (a U-shaped trap), addressed with random walks or harmonic potentials.
**Past KTU question:** Describe the concept of potential field-based path planning in mobile robots.

## Bug algorithm
Bug0/1/2 move straight toward the goal, follow an obstacle boundary when blocked, and leave when the goal direction is clear (Bug2) or at the closest boundary point (Bug1). They are simple and use only local sensing, but paths are not optimal.
**Past KTU question:** Explain the bug algorithm for obstacle avoidance in mobile robotics.

## Quick self-check
1. Which PID term removes steady-state error? - The integral term.
2. What is the SLAM posterior? - p(x_t, m | z_1:t, u_1:t).
3. Why can potential fields fail? - Local minima trap the robot before the goal.
