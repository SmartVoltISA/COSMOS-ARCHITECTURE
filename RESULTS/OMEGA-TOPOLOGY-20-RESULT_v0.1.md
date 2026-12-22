# Ω-Topology-20 — Exploratory result v0.1

## Execution and reproducibility correction
The first execution exposed process-dependent iteration over a Python set when assigning random audit errors. This made the first SCC/TRUST figures non-reproducible across fresh processes. The model was corrected to iterate over sorted observed edges. The corrected saved model was then run twice in separate processes for 360 runs each; the two CSV outputs were byte-identical. All figures below are from the corrected reproducible version. This correction is explicitly retained in the record.

Each case contains 24 base facts, 80 derived claims, and injected cyclic dependencies. The oracle uses least-fixed-point semantics for monotone Boolean rules.

## Aggregate means by condition

| Hidden / false / delay | Method | Precision | Recall | State mismatches |
|---|---|---:|---:|---:|
| 10% / 5% / 1 | FIXED | 17.35% | 89.59% | 4.20 |
| 10% / 5% / 1 | TRUST | 22.63% | 77.61% | 6.35 |
| 10% / 5% / 1 | SCC | 21.66% | 78.31% | 6.43 |
| 25% / 15% / 3 | FIXED | 14.66% | 75.94% | 9.33 |
| 25% / 15% / 3 | TRUST | 33.99% | 34.94% | 7.98 |
| 25% / 15% / 3 | SCC | 30.22% | 37.22% | 8.50 |
| 40% / 30% / 6 | FIXED | 14.74% | 86.26% | 12.73 |
| 40% / 30% / 6 | TRUST | 53.87% | 17.04% | 8.70 |
| 40% / 30% / 6 | SCC | 47.11% | 25.17% | 9.38 |

## Findings
1. FIXED preserves more reachability and has the highest recall in all three tested conditions, but precision is poor because false edges inflate the predicted impact region.
2. TRUST improves precision as audit noise increases, but recall falls sharply under high missing-edge and delayed-audit conditions.
3. SCC's provisional retention of unaudited edges inside observed strongly connected components improves recall over TRUST in all three conditions, but remains below FIXED recall.
4. State mismatches remain nonzero for every method. Better impact-boundary precision/recall does not guarantee correct recomputation of cyclic rule values.
5. In the high-noise condition, TRUST reaches 53.87% precision but only 17.04% recall; FIXED reaches 86.26% recall but only 14.74% precision.

## Interpretation and status
**UNRESOLVED / REQUIRES REPLICATION.** No tested policy simultaneously provides high precision, high recall, and zero state mismatch. The SCC heuristic is not validated as a general solution.

A critical limitation: local rule evaluation treats missing/unavailable premises as absent. This is an operational simplification, not a valid general semantics for unknown dependencies. The next model should represent each premise as TRUE / FALSE / UNKNOWN / CONFLICT and propagate uncertainty through cyclic components rather than silently deleting unknown premises.

## Next experiment
Ω-Topology-21 should compare three-valued/four-valued fixed-point semantics, SCC-level quarantine, and explicit uncertainty propagation. It should distinguish false, missing, unverified, and contradictory dependency reports.
