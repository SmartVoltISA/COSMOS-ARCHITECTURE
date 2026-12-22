# Ω-Topology-17 — Exploratory result v0.1

## Execution
The saved Python model was executed directly: 100 seeds × 3 perturbation scenarios × 3 methods = 900 runs. Each graph contained 40 base facts and 180 derived claims.

## Reproduction check

On 2026-12-23, the exact committed model file was fetched from `main` and executed directly with `--replicates 100`. It completed 900 runs. The grouped means below reproduced the values recorded in this report (within displayed rounding). This verifies reproducibility of this saved implementation, not external validity of the model.

## Mean results

| Scenario | Method | Affected derived | Recomputed | Mismatches | Stale affected |
|---|---|---:|---:|---:|---:|
| Local (1 base) | FULL | 60.52 | 180.00 | 0.00 | 0.00 |
| Local (1 base) | LOCAL | 60.52 | 60.52 | 0.00 | 0.00 |
| Local (1 base) | RADIUS2 | 60.52 | 16.89 | 1.57 | 1.57 |
| Cluster (3 bases) | FULL | 131.51 | 180.00 | 0.00 | 0.00 |
| Cluster (3 bases) | LOCAL | 131.51 | 131.51 | 0.00 | 0.00 |
| Cluster (3 bases) | RADIUS2 | 131.51 | 58.19 | 7.16 | 7.16 |
| Broad (10 bases) | FULL | 150.26 | 180.00 | 0.00 | 0.00 |
| Broad (10 bases) | LOCAL | 150.26 | 150.26 | 0.00 | 0.00 |
| Broad (10 bases) | RADIUS2 | 150.26 | 106.81 | 6.44 | 6.44 |

## Interpretation

1. **Exact local propagation matched full recomputation.** Across all tested scenarios, LOCAL had zero mismatches and zero stale affected claims.
2. **The impact boundary depended on the perturbation size and overlap.** A single changed base fact affected about 60.52 of 180 derived claims; three clustered changes affected 131.51; ten broad changes affected 150.26.
3. **Local recomputation reduced work.** Compared with FULL, LOCAL recomputed about 66.4% fewer derived nodes in the local scenario, 26.9% fewer in the clustered scenario, and 16.5% fewer in the broad scenario.
4. **A fixed two-edge propagation radius was insufficient.** RADIUS2 left stale affected claims in all three scenarios. This demonstrates why propagation must follow actual dependency paths rather than a fixed neighborhood radius.
5. **Unaffected derived nodes were preserved.** LOCAL made zero unintended changes outside the affected dependency boundary.

## Status
**SUPPORTED within this DAG model; REQUIRES REPLICATION.** The result depends on a known, correct dependency graph and acyclic support rules. It does not establish correct impact detection when dependencies are missing, uncertain, or cyclic.

## Next test
Introduce uncertain or missing dependency edges and cyclic strongly connected components. Measure false-negative impact detection, unnecessary recomputation, and whether the system can conservatively widen the impact boundary when dependency completeness is uncertain.
