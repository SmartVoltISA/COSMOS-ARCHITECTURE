# Ω-Topology-16 — Exploratory result v0.1

## Execution
Saved Python model was executed directly: 100 paired seeds × 3 policies × 180 ticks = 300 runs.

## Main results
| Policy | Mean accuracy | Mean coverage | Mean UNKNOWN | Mean CONFLICT | Blackout coverage | Final coverage |
|---|---:|---:|---:|---:|---:|---:|
| retain | 100.00% | 64.31% | 18.94 | 24.60 | 72.50% | 72.50% |
| decay | 100.00% | 51.34% | 34.40 | 24.97 | 37.69% | 72.50% |
| timeweight | 100.00% | 66.35% | 20.40 | 20.66 | 77.19% | 72.50% |

## Paired comparisons (100 seeds; bootstrap 95% intervals)
- retain − decay blackout coverage: +34.81 percentage points; CI +33.24 to +36.37 pp.
- timeweight − decay blackout coverage: +39.51 pp; CI +38.12 to +40.90 pp.
- retain − timeweight blackout coverage: −4.69 pp; CI −5.40 to −4.01 pp.
- timeweight − retain mean CONFLICT count: −3.95 claims; CI −4.38 to −3.52.
- retain − decay mean coverage: +12.97 pp; CI +12.41 to +13.54 pp.

## Interpretation
1. Treating silence as loss of truth caused a large temporary collapse in coverage. Retention preserved previously resolved claims during the blackout.
2. Time weighting retained slightly more coverage than simple retention in this event schedule and reduced the average number of CONFLICT states. This does not establish that decay is generally beneficial; discounting can erase valuable evidence or make stale evidence appear resolved.
3. All three policies reported 100% accuracy among resolved claims. This is a property of this synthetic data generator and should not be interpreted as real-world reliability. The generator supplies repeated mostly correct reports and the evaluator has access to hidden truth.
4. The narrow supported result is that absence of new information should not automatically be interpreted as falsity. Evidence ageing and evidence contradiction need separate state transitions.

## Status
**SUPPORTED WITHIN THIS SYNTHETIC MODEL / REQUIRES REPLICATION.** Follow-up should vary report error rates, source reliability, decay half-life, thresholds, and blackout duration; it should also test provenance and genuinely cyclic inference.
