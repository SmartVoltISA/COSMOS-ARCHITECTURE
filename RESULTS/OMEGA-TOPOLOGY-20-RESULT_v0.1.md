# Ω-Topology-20 — Exploratory result v0.1

## Execution
The saved model was executed for 40 seeds, 3 conditions, and 3 methods: 360 runs. Each case contains 24 base facts, 80 derived claims, and injected cyclic dependencies. The oracle uses least-fixed-point semantics for monotone Boolean rules.

## Aggregate means by condition

| Hidden / false / delay | Method | Precision | Recall | State mismatches |
|---|---|---:|---:|---:|
| 10% / 5% / 1 | FIXED | 17.35% | 89.59% | 4.20 |
| 10% / 5% / 1 | TRUST | 21.86% | 70.03% | 6.88 |
| 10% / 5% / 1 | SCC | 21.36% | 70.37% | 7.03 |
| 25% / 15% / 3 | FIXED | 14.66% | 75.94% | 9.33 |
| 25% / 15% / 3 | TRUST | 31.46% | 40.43% | 8.63 |
| 25% / 15% / 3 | SCC | 28.88% | 44.18% | 9.05 |
| 40% / 30% / 6 | FIXED | 14.74% | 86.26% | 12.73 |
| 40% / 30% / 6 | TRUST | 54.31% | 13.08% | 9.15 |
| 40% / 30% / 6 | SCC | 41.82% | 23.45% | 10.33 |

## Findings
1. FIXED preserves more reachability and therefore has higher recall in all three tested conditions, but precision is poor because false edges inflate the predicted impact region.
2. TRUST improves precision as audit noise increases, but recall collapses under high missing-edge and delayed-audit conditions. It becomes too conservative.
3. SCC's provisional retention of unaudited edges inside observed cycles improves recall over TRUST in medium and high-noise conditions, but does not outperform FIXED recall. It also retains more false-positive impact.
4. State mismatches remain nonzero for every method. A more accurate impact boundary does not automatically guarantee correct recomputation of cyclic rule values.
5. The high-noise condition shows the trade-off most clearly: TRUST precision 54.31% but recall only 13.08%; FIXED recall 86.26% but precision 14.74%.

## Interpretation and status
**UNRESOLVED / REQUIRES REPLICATION.** No tested policy simultaneously provides high precision, high recall, and zero state mismatch. The SCC heuristic is not validated as a general solution.

A critical limitation: local rule evaluation treats missing/unavailable premises as absent. This is an operational simplification, not a valid general semantics for unknown dependencies. The next model should represent each premise as TRUE / FALSE / UNKNOWN / CONFLICT and propagate uncertainty through cyclic components rather than silently deleting unknown premises.

## Next experiment
Ω-Topology-21 should compare four-valued or three-valued fixed-point semantics, SCC-level quarantine, and explicit uncertainty propagation. It should distinguish:
- a false dependency,
- a missing dependency,
- an unverified dependency,
- and a contradictory dependency report.
