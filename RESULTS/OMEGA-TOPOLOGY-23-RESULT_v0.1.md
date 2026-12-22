# Ω-Topology-23 — Exploratory result v0.1

## Execution and reproducibility
The saved model was executed for 60 seeds × 4 conditions × 3 methods = 720 runs. A second independent process execution produced a byte-identical CSV.
CSV SHA-256: `170ef4e22ac50766eba414628df7ef924b6e250a5bd0066804d7dd9f1974d499`.

## Mean accuracy

| Condition | COUNT | ROOT_DEDUP | WEIGHTED_PROVENANCE |
|---|---:|---:|---:|
| Baseline | 95.10% | 95.10% | 96.50% |
| Copying | 93.38% | 93.38% | 95.46% |
| Copy + drift | 89.88% | 89.88% | 93.54% |
| Adverse | 85.42% | 85.42% | 85.83% |

## Additional observations
- Actual copied-report fraction: 0.00%, 26.21%, 26.34%, and 38.24%.
- In the adverse condition, WEIGHTED_PROVENANCE accuracy on audited claims fell to 79.72%, while unaudited accuracy was 87.87%. An imperfect audit combined with excessive weight can harm results.
- COUNT and ROOT_DEDUP had identical aggregate accuracy at displayed precision in the copying conditions. In this model, copied reports often reinforce the same sign and the signal remains moderately strong. Deduplication showed no measurable aggregate advantage. This is a negative result, not proof that source dependence is harmless.
- Provenance weighting helped in baseline, copying, and drift conditions, but its advantage nearly disappeared in the adverse condition.

## Interpretation and status
**SUPPORTED only within this synthetic model; REQUIRES REPLICATION.** Provenance-aware weighting can help when reliability and evidence age are reasonably calibrated. It can fail when an authoritative source is wrong and over-weighted. Report count is not equivalent to independent evidence.

## Architectural consequence
Store separately: report content; source identity; provenance/root lineage; timestamp and validity interval; estimated reliability with uncertainty; audit status and authority; revision history.

Do not convert report count directly into confidence. Do not give an audit unlimited authority: preserve its provenance and allow correction if it is later shown wrong.

## Next experiment
Ω-Topology-24 should test adversarial collusion: sources that deliberately coordinate false reports, mimic independent provenance, and adapt after audits. Compare robust aggregation, provenance clustering, and delayed independent verification.
