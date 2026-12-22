# Ω-Topology-15 — Exploratory result v0.1

## Execution
Saved Python model executed directly: 100 paired seeds × 4 inference policies = 400 runs. Each case has 30 base propositions, 100 derived propositions and 12 injected bidirectional dependency links.

## Main results
| Policy | Accuracy among resolved | Coverage | Incorrect resolved | Unknown | Conflict |
|---|---:|---:|---:|---:|---:|
| Optimistic (U→T) | 87.39% | 81.90% | 13.36 | 6.61 | 16.92 |
| Pessimistic (U→F) | 82.51% | 75.22% | 17.04 | 6.61 | 25.60 |
| Kleene / preserve U | 94.60% | 59.34% | 4.33 | 19.77 | 33.09 |
| Grounded baseline | 94.60% | 59.34% | 4.33 | 19.77 | 33.09 |

## Paired comparisons
Bootstrap 95% intervals across 100 paired seeds:
- Optimistic − Kleene accuracy: −7.20 percentage points; CI −8.52 to −5.94 pp.
- Optimistic − Kleene coverage: +22.56 pp; CI +20.62 to +24.50 pp.
- Pessimistic − Kleene accuracy: −12.09 pp; CI −13.79 to −10.40 pp.
- Grounded − Kleene: exactly zero for accuracy and coverage because both use identical inference semantics.

## Cycles
Mean cyclic nodes per case: 23.73. Under conservative Kleene semantics, mean cyclic nodes remaining unknown: 1.30. Forced optimistic and pessimistic policies left no cyclic nodes unknown, but this does not establish that they resolved cycles correctly.

## Interpretation
Preserving unknown status improved accuracy among resolved propositions compared with forcing unknown values to true or false, at the cost of lower coverage. Conflicting evidence remained visible. Some cyclic dependencies remained unresolved under conservative inference, avoiding unsupported circular certainty. This experiment does not isolate cycle-handling from three-valued logic and does not establish that these operators suffice for real knowledge graphs.

## Status
**SUPPORTED within this synthetic model; requires replication and broader tests.** Follow-up should add provenance, temporal evidence updates, explicit contradiction resolution and controlled cycle-breaking interventions.
