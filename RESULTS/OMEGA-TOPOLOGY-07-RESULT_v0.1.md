# Ω-Topology-07 — Exploratory result v0.1

## Executive result
The experiment separates operational function from global connectivity. The function-aware controller preserved all eight specified demands throughout the tested runs while the whole graph was connected for about 45.7% of ticks. In this model, global connectivity is not necessary for this task set.

Random rewiring also performed strongly (93.9% mean task success), while local co-activation rewiring achieved 46.2%. The no-rewiring negative control fell to 8.2%.

## Run accounting
48 runs: 12 paired seeds × 4 arms; 24 vertices; initial cycle plus 12 random chords (36 edges); 8 demand pairs per seed; 180 ticks; one random edge removal per tick. Rewiring arms add one edge per tick.

## Aggregate results

| Arm | Mean task success | Final task success | Mean task efficiency | Connected fraction |
|---|---:|---:|---:|---:|
| No rewiring | 8.16% | 0.00% | 0.0328 | 4.58% |
| Local co-activation | 46.20% | 33.33% | 0.2788 | 4.95% |
| Random rewiring | 93.93% | 96.88% | 0.4368 | 44.68% |
| Function-aware | 100.00% | 100.00% | 0.9894 | 45.74% |

All arms began at 100% task success.

## Paired comparisons
Across 12 paired seeds:
- Function-aware minus random mean task-success difference: +6.07 percentage points; function-aware won 12/12 seeds. Paired bootstrap 95% interval: +3.83 to +8.56 points.
- Function-aware minus local: +53.80 points; won 12/12; paired bootstrap interval +45.62 to +61.28 points.
- Random minus local: +47.73 points; won 12/12.

Intervals quantify seed variation for this exact model; they do not correct model-selection bias or lack of preregistration.

## Interpretation
1. Function can survive without global connectivity: task pairs can remain connected by short paths inside separate components.
2. This local co-activation heuristic performed substantially worse than random rewiring under this parameterization.
3. Random rewiring was surprisingly effective because the rewiring arms maintained edge count near 36.
4. Function-aware success is controller-dependent: the controller was given all demand pairs and optimized them directly. This is not spontaneous emergence.
5. Connectivity and function are distinct state variables; connectivity alone is insufficient to characterize operational performance.

## Limitations
One parameter point, 12 seeds, no independent preregistration; fixed external tasks; global information and direct objective access for function-aware controller; exactly one edge failure per tick. No derivation of Ω or physical law is established.

## Next: Ω-Topology-08
Test whether a system can infer and preserve an initially hidden task set from local observations, without direct access to demand pairs or a global objective evaluator. Include fixed, changing, and withheld-task generalization; a shuffled-inference control; and preregistered success/failure criteria.
