# Ω-Topology-10 — Exploratory result v0.1

## Executive result
Distributed local memory matched centralized memory exactly on all recorded aggregate metrics and on every paired seed in this implementation. Both preserved all training tasks on average, but their held-out performance was lower than random rewiring. Random rewiring preserved global connectivity much more often.

The exact equality is an important structural result but also a limitation of this particular rule: every observed edge is recorded symmetrically at both endpoints, and the mutual-nomination rule therefore reconstructs the same highest-evidence missing edge selected by the centralized counter in these runs. This does not yet demonstrate a general advantage of decentralization.

## Run accounting
- 120 runs: 30 paired seeds × 4 modes.
- 28 vertices; initial cycle plus 14 random chords (42 edges).
- Six training and two held-out tasks per seed.
- 160 ticks; one uniformly random edge failure per tick.
- Training episodes traverse currently available shortest paths. Each traversed endpoint records its incident transition locally.
- Central mode aggregates all evidence; distributed mode uses endpoint-local memory and mutual nomination.

## Aggregate results

| Mode | Mean training success | Mean held-out success | Connected time | Final components | Mean edges |
|---|---:|---:|---:|---:|---:|
| No memory | 10.58% | 11.38% | 4.69% | 28.00 | 5.38 |
| Random rewiring | 94.18% | 93.15% | 38.21% | 2.00 | 42.00 |
| Central memory | 100.00% | 72.81% | 12.56% | 7.17 | 29.70 |
| Distributed memory | 100.00% | 72.81% | 12.56% | 7.17 | 29.70 |

## Paired comparisons
Paired bootstrap intervals use 20,000 resamples of the 30 seed-level differences.

- Distributed minus random, training success: +5.82 percentage points; 95% interval [+4.53, +7.20].
- Distributed minus random, held-out success: −20.33 points; interval [−29.33, −11.42].
- Distributed minus random, connected-time fraction: −25.65 points; interval [−32.06, −18.56].
- Distributed minus no-memory, training success: +89.42 points; interval [+88.72, +90.11].
- Distributed minus central: exactly zero on all metrics for all 30 paired seeds in this model.

These intervals describe variation across the selected seeds under this model; they do not remove model-selection bias or the lack of independent preregistration.

## Interpretation
1. **Local memory can preserve observed training routes.** Both memory modes maintained 100% average training-task success.
2. **Distributed and centralized memory were equivalent under this symmetric evidence rule.** Every traversed edge is recorded by both endpoints, so mutual endpoint nomination often reproduces the global maximum-evidence choice. Exact equivalence across all paired seeds indicates this implementation has not yet created a difficult coordination problem.
3. **Transfer remains incomplete.** Held-out success was 72.81%, not 100%. The memory contains transitions from training routes, some of which incidentally support held-out pairs. It does not infer a universal rule.
4. **Random redundancy preserves broader connectivity.** Random rewiring maintained 42 edges and 38.21% connected time, while memory-based repair maintained about 29.7 edges and 12.56% connected time. Random rewiring also had higher held-out success.
5. **Function and global connectivity remain distinct.** All training tasks can be maintained even when the whole graph is fragmented into multiple components.

## Limitations
- Training probes are centrally scheduled and shortest paths are computed by the environment; the simulation is not fully decentralized.
- Local endpoint memories receive the same successful traversal events; communication constraints and message loss are not modeled.
- The mutual nomination rule is unusually symmetric and may make decentralized selection collapse to centralized selection.
- Only one parameter point and 30 seeds; protocol was not independently preregistered.
- No claim about consciousness, physical space, spacetime, or a fundamental Ω law follows.

## Next experiment: Ω-Topology-11
Introduce genuinely local asynchronous agents, private noisy memories, message passing only over active edges, message loss, and delayed observations. Let agents propose repairs from local evidence without a central training scheduler or shortest-path oracle. Compare distributed consensus, independent local repair, centralized upper bound, and random rewiring. Test on unseen task pairs and a different graph family. Preregister the protocol before execution.
