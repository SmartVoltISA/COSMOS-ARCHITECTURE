# Ω-Topology-22 — Exploratory result v0.1

## Execution and reproducibility
The saved model was run for 80 seeds × 3 conditions × 3 policies = 720 runs. A second independent process execution produced byte-identical CSV output. Model SHA-256: `a1db3dff180428792c45577302801652b065544750223052a291d9ad5fa14639`. Results CSV SHA-256: `53170273e60153d57e3d733df37f087071ca11258edcb0d55f0d67bbe8f3b8cd`.

## Mean results

| Change / audit error / delay | Policy | State mismatches | Impact precision | Impact recall | Conflict nodes |
|---|---|---:|---:|---:|---:|
| 10% / 5% / 1 | NO_REVISION | 17.29 | 34.11% | 67.93% | 10.84 |
| | REPLACE_SOURCE | 10.38 | 34.11% | 67.93% | 9.46 |
| | PROVENANCE | 17.10 | 34.11% | 67.93% | 16.04 |
| 25% / 15% / 3 | NO_REVISION | 39.90 | 61.23% | 81.39% | 31.68 |
| | REPLACE_SOURCE | 26.66 | 61.23% | 81.39% | 24.35 |
| | PROVENANCE | 41.61 | 61.23% | 81.39% | 39.66 |
| 40% / 25% / 6 | NO_REVISION | 50.45 | 72.16% | 86.72% | 42.69 |
| | REPLACE_SOURCE | 34.79 | 72.16% | 86.72% | 28.25 |
| | PROVENANCE | 51.71 | 72.16% | 86.72% | 48.75 |

## Findings
1. **No revision leaves stale beliefs.** State mismatches rise with the proportion of changed facts.
2. **Replacing all evidence with one audit report performs best in this synthetic setup.** It reduces mismatch counts, but discards independent source history and can be unsafe when the audit is wrong.
3. **Source-specific provenance preservation did not improve accuracy here.** It often retained contradictory support from other sources. In this experiment, that increased CONFLICT counts and sometimes increased state mismatches.
4. **Impact-boundary precision/recall are identical across policies.** The dependency graph and changed base facts are identical; these metrics measure structural reachability, not belief revision quality.
5. All runs converged, but convergence alone does not imply correctness.

## Status
**UNRESOLVED / REQUIRES REPLICATION.** The result does not support a universal preference for wholesale replacement or provenance retention. It shows a trade-off: discarding old evidence can improve agreement with the current oracle in this model, while retaining source history preserves visible disagreement.

## Architectural consequence
Store evidence immutably with source, timestamp, and revision lineage. Keep the active belief as a derived view, not as the only surviving record. An audit should be able to supersede a specific source assertion without silently erasing independent evidence. Resolution policy must be explicit and domain-dependent.

## Next experiment
Ω-Topology-23 should vary source reliability, audit authority, correlated source errors, and evidence expiry. Compare source-specific revision, weighted aggregation, quorum, and authoritative correction while preserving a complete audit trail.
