# Ω-Topology-18 — Exploratory result v0.1

## Execution
The saved model was run directly with 20 seeds. This produced 720 graph/scenario/visibility cases and 2,880 method rows (four methods per case). Each graph had 40 base and 180 derived nodes.

## Overall means across all cases

| Method | Mean true affected | Mean predicted | Mean missed | Mean extra | Mean recall |
|---|---:|---:|---:|---:|---:|
| ORACLE | 118.02 | 118.02 | 0.00 | 0.00 | 1.000 |
| EXPANDED | 118.02 | 96.62 | 21.39 | 0.00 | 0.801 |
| VISIBLE | 118.02 | 79.89 | 38.12 | 0.00 | 0.650 |
| RADIUS2 | 118.02 | 43.36 | 74.66 | 0.00 | 0.341 |

## EXPANDED method: mean missed affected nodes by visibility regime

| Hidden edges | Discovery 0% | Discovery 25% | Discovery 50% | Discovery 100% |
|---:|---:|---:|---:|---:|
| 10% | 13.82 | 10.90 | 7.18 | 0.00 |
| 25% | 40.85 | 27.52 | 19.15 | 0.00 |
| 40% | 63.65 | 43.13 | 30.53 | 0.00 |

At 100% discovery, EXPANDED reconstructs the complete edge set and matches ORACLE in this simulation. This is a built-in boundary condition, not evidence that real systems can discover all hidden dependencies.

## Interpretation
1. Incomplete dependency maps create systematic false negatives: VISIBLE misses downstream affected nodes.
2. Revealing additional hidden edges improves recall in every tested missing-edge regime.
3. The improvement is graded, not magical: with 40% hidden edges and 50% discovery, EXPANDED still misses an average 30.53 affected nodes.
4. RADIUS2 is consistently weaker because true effects can travel through longer dependency paths.
5. No extra recomputations occurred in this setup because every supplied edge was a true edge; false-positive edges were not modeled.

## Status
**SUPPORTED within this synthetic DAG model; REQUIRES REPLICATION.** The result supports a narrow claim: when dependencies are missing, exact local recomputation cannot be guaranteed from the visible graph alone; discovering more true dependencies improves impact recall. It does not establish a general mechanism for discovering unknown dependencies.

## Next test
Introduce false-positive edges and competing evidence for dependency existence. Measure the trade-off between missed impact and unnecessary recomputation, then add cycles and delayed edge discovery.
