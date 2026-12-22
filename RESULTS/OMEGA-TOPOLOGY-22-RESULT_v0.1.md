# Ω-Topology-22 — Exploratory result v0.1

## Execution and reproducibility
80 seeds × 3 conditions × 3 policies = 720 runs. A second independent process execution produced byte-identical CSV output.
- Model SHA-256: `205ae087dcdaa5358263e3ee7f8e22861a21e42df08da573c8a163cca15c167a`
- Results CSV SHA-256: `a42daf2a6d55b6cd3bad9d33e2221b85df389af4f13bd08468fdcc5b7bc3ab4e`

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
| | REPLACE_SOURCE | 50.45 | 72.16% | 86.72% | 42.69 |
| | PROVENANCE | 50.45 | 72.16% | 86.72% | 42.69 |

## Findings
1. NO_REVISION leaves stale beliefs; mismatches rise with the number of changed base facts.
2. REPLACE_SOURCE performs best in the two conditions where the audit arrives by decision time. It reduces mismatches but discards independent source history and can be unsafe when the audit is wrong.
3. PROVENANCE did not improve accuracy here. It retained contradictory support from other sources; mismatch and CONFLICT counts were often higher.
4. The longest-delay audit arrived after the fixed decision time. All three policies therefore produced identical results in the high-delay condition. This is an explicit delayed-information control, not evidence that the policies are generally equivalent.
5. Impact-boundary precision and recall are identical across policies because the dependency graph and changed base facts are identical. They measure structural reachability, not belief-revision quality.

## Status
**UNRESOLVED / REQUIRES REPLICATION.** The model shows a trade-off between replacing stale evidence and retaining independent source history. It does not justify universal wholesale replacement or universal provenance retention.

## Architectural consequence
Store evidence immutably with source, timestamp, and revision lineage. Keep the active belief as a derived view, not the only surviving record. An audit should be able to supersede a specific source assertion without silently erasing independent evidence. Resolution policy must be explicit and domain-dependent.

## Next experiment
Ω-Topology-23 should vary source reliability, audit authority, correlated source errors, and evidence expiry. Compare source-specific revision, weighted aggregation, quorum, and authoritative correction while preserving a complete audit trail.
